"""Induce one conditional rule per concrete action from public training triples."""
import sys
from functools import partial

from ..event_library import CountedFactory, read, run_library, usage
from .event_family import partition_actions
from .group_refinement import VERSION
from .l1_verification import verification_mode
from .l2_refinement import refine_group
from . import selection_policy
from .synthesize_skills import main


def run_instance(inputs, instance, args, factory):
    mode = verification_mode(args, inputs.family)
    if getattr(args, 'no_replay', False):
        version, title = selection_policy.publication(inputs.family, instance, l1_check=getattr(args, 'l1_check', None))
        if args.max_reflections:
            raise ValueError('--no-replay cannot run reflections')
        if version == selection_policy.BOOLEAN_VERSION:
            # The default event partition unites all four labels under submitted:*.
            return run_library(inputs, instance, args, factory, version, refine_group,
                               proposal_only=True, title=title, l1_mode=mode)
        return run_library(inputs, instance, args, factory, version, refine_group,
                           partitioner=partial(partition_actions, selection=True),
                           parallel_actions=True, proposal_only=True, title=title,
                           l1_mode=mode)
    return run_library(inputs, instance, args, factory, VERSION, refine_group,
                       partitioner=partition_actions, parallel_actions=True, l1_mode=mode)


if __name__ == '__main__':
    sys.exit(main(runner=run_instance, allow_no_replay=True, description=__doc__))
