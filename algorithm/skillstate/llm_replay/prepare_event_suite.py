"""Plan v8 event-conditioned generation for the complete benchmark catalog."""
import argparse
from collections import Counter
from pathlib import Path

from ..event_library import read, training_scope
from ..python_replay.bucket_skills import build_tasks, dump, l1_reuse_plan
from ..python_replay.effect_buckets import action_section, for_family
from ..python_replay.l2_refinement import prepare
from ..python_replay.python_triples import catalog
from .action_rules import PROTOCOL
from .event_family import partition, partition_actions
from .group_refinement import VERSION
from . import l1_cross, l1_prediction, l1_verification, selection_policy


def training_plan(data, instance, training_ids, l1_file, *, cross=False, selection=False):
    section = action_section(data, instance)
    tasks = build_tasks(data, instance)
    seen = {r['case'] for task in tasks for r in task['evidence']}
    seen.update(r['case'] for name in ('completion_steps', 'protocol_steps') for r in section.get(name, []))
    if seen != training_ids or len(training_ids) != 20:
        raise ValueError(f'{instance}: bucket coverage differs from the twenty public training cases')

    # These placeholders are used only to project the records for planning.
    preview = [dict(bucket=task, skill='Planning only') for task in tasks]
    cards, evidence, records = prepare(preview, data, instance)
    family = data.get('families', {}).get(instance)
    if family == 'boolean' and cross and selection:
        groups = partition(cards, records)
    else:
        groups = [] if evidence.get('case_outcomes') and not cards else partition_actions(
            cards, records, selection=selection)
    reuse = False
    if l1_file.is_file():
        try:
            reuse_plan = l1_reuse_plan(read(l1_file), data, instance)
        except ValueError:
            pass  # Generate fresh L1 for incompatible archived buckets.
        else:
            # load_l1 regenerates cards whose learnable membership changed.
            reuse = all(row is None or row['skill'].strip() for _, row in reuse_plan)
    plan = dict(training_cases=len(seen), records=len(records), cards=len(cards), groups=len(groups),
                reuse_l1=reuse)
    if cross:
        if family in ('dependency', 'state_prediction', 'boolean'):
            target, _, schema = l1_prediction.profile(family, instance)
            for task in tasks:
                l1_prediction.examples(task, target, schema, state_cross=family == 'state_prediction',
                                       boolean_cross=family == 'boolean')
        siblings = l1_cross.siblings(tasks, family=family)
        plan['cross_members'] = sum(len(b['evidence']) for others in siblings.values() for b in others)
    return plan


def build_plan(root, l1_check='review', *, dependency_no_replay=False, state_no_replay=False,
               selection_no_replay=False, boolean_no_replay=False, only_family=None):
    from evaluation.baseline_suites import Suite
    from skill_experiments.family_inputs import FamilyInputs

    expected = catalog()
    if only_family:
        expected = {key for key in expected if key[0] == only_family}
        if not expected:
            raise ValueError(f'Unknown benchmark family: {only_family}')
    plans = {}
    for path in sorted((root / 'inputs').glob('*/*-buckets.json')):
        family = path.parent.name
        if only_family and family != only_family:
            continue
        data = for_family(read(path), family)
        for instance in data['instances']:
            key = family, instance
            if key not in expected or key in plans:
                raise ValueError(f'Unexpected or duplicate instance: {family}/{instance}')
            inputs = FamilyInputs(family, instance)
            if not inputs.pyramid_context.strip():
                raise ValueError(f'Missing public task context for {family}/{instance}')
            state_first = family == 'state_prediction' and state_no_replay
            boolean_first = family == 'boolean' and boolean_no_replay
            selection = (selection_no_replay and family == 'multi_select'
                         and instance[:-2] in selection_policy.SELECTION_TOOLS)
            check_inputs = state_first or boolean_first or selection
            if check_inputs or (family == 'multi_select' and instance.startswith('OL')):
                training_ids, section, _ = training_scope(inputs, instance, data, selection=check_inputs)
            else:
                training_ids = {inputs.training_id(row) for row in inputs.training(instance)}
            method = ('review' if l1_check == 'predict_cross' and family not in l1_verification.CROSS_FAMILIES
                      else l1_check)
            training = training_plan(data, instance, training_ids, root / 'l1' / family / instance / 'skills.json',
                                     cross=method == 'predict_cross', selection=selection or boolean_first)
            suite = Suite(family, instance)
            if len(suite.questions) != 12 or (family == 'multi_select' and suite.protocol != 'interactive'):
                raise ValueError(f'Unexpected held-out plan for {family}/{instance}')
            plans[key] = dict(family=family, instance=instance, buckets=path.relative_to(root).as_posix(),
                              algorithm=VERSION, verification_protocol=PROTOCOL, **training,
                              protocol=suite.protocol, heldout_cases=len(suite.questions),
                              case_workers=12, external_run=None)
            if state_first or boolean_first or selection or (family == 'dependency' and dependency_no_replay):
                version, _ = (selection_policy.selection_publication(inputs, instance, section) if selection
                              else selection_policy.publication(family, instance, l1_check=method))
                plans[key].update(no_replay=True, algorithm=version, verification_protocol=None)
            predictive_dependency = family == 'dependency' and method in ('predict', 'predict_cross')
            if family in l1_verification.DEFAULT_FAMILIES or predictive_dependency:
                plans[key]['l1_verification'] = dict(algorithm=l1_verification.check_version(family, method),
                                                     max_rewrites=l1_verification.MAX_L1_REWRITES)
                if predictive_dependency or (family in ('state_prediction', 'boolean') and method == 'predict_cross'):
                    plans[key]['reuse_l1'] = False
                    plans[key]['l1_verification']['prediction_target'] = l1_prediction.profile(family, instance)[0]
                elif selection and method in ('predict', 'predict_cross'):
                    plans[key]['l1_verification']['prediction_target'] = l1_prediction.profile(family, instance)[0]
                if method != 'review':
                    plans[key]['l1_verification']['mode'] = method
                if method == 'predict_cross':
                    plans[key]['l1_verification']['cross_members'] = plans[key].pop('cross_members')
    if expected != plans.keys():
        missing = ', '.join(f'{f}/{i}' for f, i in sorted(expected - plans.keys()))
        raise ValueError(f'Missing public bucket inputs for: {missing}')
    return sorted(plans.values(), key=lambda p: (int(p['instance'][-2:]), p['family'], p['instance']))


def validate_library(folder, job):
    """Check the completed library against its training plan before evaluation."""
    manifest = read(folder / 'manifest.json')
    if manifest.get('status') != 'completed':
        raise ValueError('Missing completed generation manifest')
    if manifest['family'] != job['family'] or manifest['instance'] != job['instance']:
        raise ValueError('Library identity differs from the dispatched instance')
    if job.get('l1_verification'):
        receipt = manifest.get('l1_verification', {})
        expected_l1 = dict(job['l1_verification'], cards=job['cards'], members=job['records'])
        selected = receipt.get('selected_rounds', {})
        unresolved = receipt.get('unresolved', [])
        required = {bid for group in manifest['groups'] for bid in group['bucket_ids']}
        if (any(receipt.get(k) != v for k, v in expected_l1.items())
                or set(selected) != required or len(selected) != job['cards']
                or any(type(n) is not int or not 0 <= n <= expected_l1['max_rewrites'] for n in selected.values())
                or not set(unresolved) <= required or len(set(unresolved)) != len(unresolved)
                or receipt.get('passed') != job['cards'] - len(unresolved)):
            raise ValueError('L1 verification differs from the planned protocol or training coverage')
        if expected_l1.get('mode') in ('predict', 'predict_cross'):
            counts = receipt.get('prediction_counts', {})
            values = [counts.get(k) for k in ('consistent', 'contradicted', 'unknown')]
            if any(type(n) is not int or n < 0 for n in values) or sum(values) != job['records']:
                raise ValueError('Incomplete L1 prediction coverage')
            errors = values[1] + values[2]
            if expected_l1['mode'] == 'predict_cross':
                counts = receipt.get('cross_counts', {})
                blind = job['family'] == 'boolean' and expected_l1['algorithm'] == l1_cross.BOOLEAN_VERSION
                verdicts = set(l1_cross.BOOLEAN_VERDICTS if blind else l1_cross.VERDICTS)
                if not isinstance(counts, dict) or set(counts) != verdicts:
                    raise ValueError('Invalid L1 cross-bucket verdicts')
                missing = receipt.get('without_cross_evidence')
                if (job['family'] not in l1_verification.CROSS_FAMILIES
                        or any(type(n) is not int or n < 0 for n in counts.values())
                        or sum(counts.values()) != expected_l1.get('cross_members')
                        or not isinstance(missing, list) or not set(missing) <= required
                        or len(set(missing)) != len(missing)
                        or bool(expected_l1['cross_members']) != bool(required - set(missing))):
                    raise ValueError('Incomplete L1 cross-bucket coverage')
                if blind and receipt.get('cross_coverage') != l1_cross.boolean_coverage(counts):
                    raise ValueError('Invalid Boolean cross-bucket prediction coverage')
                errors += counts['counterexample'] + counts.get('uncertain', 0)
            if bool(errors) != bool(unresolved):
                raise ValueError('Incomplete L1 prediction coverage')
    if 'algorithm' in job:
        if manifest.get('algorithm') != job['algorithm']:
            raise ValueError('Library algorithm differs from the planned version')
        no_replay = job.get('no_replay', False)
        if no_replay and manifest.get('replay') is not False:
            raise ValueError('Expected an L2 library without replay')
        for group in manifest['groups']:
            refinement = read(folder / group['directory'] / 'refinement.json')
            if ('verification_protocol' not in refinement
                    or refinement['verification_protocol'] != job['verification_protocol']):
                raise ValueError('Action group replay protocol differs from the plan')
            if no_replay and (refinement.get('max_reflections') != 0 or refinement.get('selection') != ['first proposal']):
                raise ValueError('Expected an unrefined first proposal')
        if job['algorithm'] == selection_policy.BOOLEAN_VERSION:
            if not no_replay or job['family'] != 'boolean' or len(manifest['selections']) != 1:
                raise ValueError('Expected a single free-text Boolean skill')
            entry = manifest['selections'][0]
            if entry.get('selected_round') != 0 or entry.get('output_format') != 'free_text':
                raise ValueError('Expected the first Boolean skill as free text')
            source = folder / entry['directory']
            raw = read(source / 'round-0/candidate/result.json')['value']
            if not isinstance(raw, str) or any(p.read_bytes() != raw.encode('utf-8') for p in (
                    source / 'SKILL.md', folder / 'SKILL.md', folder / 'SKILL_LIBRARY.md')):
                raise ValueError('Boolean skill differs from the model response')
        elif any(entry.get('rules') != 1 or (entry.get('selected_round') != 0 if no_replay
                                             else entry.get('operational_rules') != 1)
                 for entry in manifest['selections']):
            raise ValueError('Expected one v8 rule per concrete action')
    expected = {g['event_family'] for g in manifest['groups']}
    if job.get('algorithm') == selection_policy.BOOLEAN_VERSION and expected != {'submitted:*'}:
        raise ValueError('Expected a single Boolean submission policy')
    selected = {g['event_family'] for g in manifest['selections']}
    if len(expected) != job['groups'] or expected != selected or len(manifest['selections']) != len(expected):
        raise ValueError('Incomplete group selection')
    data = (folder / 'SKILL_LIBRARY.md').read_bytes()
    if not data.strip():
        raise ValueError('Empty library')
    return data


def write_plan(root, l1_check='review', *, dependency_no_replay=False, state_no_replay=False,
               selection_no_replay=False, boolean_no_replay=False, only_family=None):
    plan = build_plan(root, l1_check, dependency_no_replay=dependency_no_replay,
                      state_no_replay=state_no_replay, selection_no_replay=selection_no_replay,
                      boolean_no_replay=boolean_no_replay, only_family=only_family)
    target = root / 'plan.json'
    if target.exists() and read(target) != plan and (root / 'jobs').exists():
        raise ValueError('Existing job receipts belong to a different plan. Use a fresh run directory.')
    dump(target, plan)
    print(f'{len(plan)} instances, {sum(p["groups"] for p in plan)} action groups, '
          f'{sum(p["heldout_cases"] for p in plan)} held-out cases', dict(Counter(p['family'] for p in plan)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run_dir', type=Path, help='Run directory containing inputs/<family>/*-buckets.json')
    parser.add_argument('--family', help='Require the complete plan for just this benchmark family')
    parser.add_argument('--l1-check', choices=l1_verification.CHECKS, default='review',
                        help='predict_cross applies to multi_select, state_prediction, boolean and dependency.')
    parser.add_argument('--boolean-no-replay', action='store_true',
                        help='Publish the first L2 proposal for MX, OD, CO and HT without L2 replay.')
    parser.add_argument('--state-no-replay', action='store_true',
                        help='Publish the first L2 proposal for P, TK, Q and rail R without L2 replay.')
    parser.add_argument('--dependency-no-replay', action='store_true',
                        help='Publish the first L2 proposal for CU, FP, ledger R and W without L2 replay.')
    parser.add_argument('--selection-no-replay', action='store_true',
                        help='Publish round-zero decisions for GB, MR v2 and OL v3 without L2 replay.')
    args = parser.parse_args()
    write_plan(args.run_dir, args.l1_check, dependency_no_replay=args.dependency_no_replay,
               state_no_replay=args.state_no_replay, selection_no_replay=args.selection_no_replay,
               boolean_no_replay=args.boolean_no_replay, only_family=args.family)
