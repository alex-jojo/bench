"""Build an event-conditioned L2 library using applicability and Python policy replay."""
import sys

from ..event_library import run_library
from ..llm_replay.synthesize_skills import main
from .l2_refinement import EVENT_PROTOCOL, refine_group


def run_instance(inputs, instance, args, factory):
    return run_library(inputs, instance, args, factory, EVENT_PROTOCOL, refine_group)


if __name__ == '__main__':
    sys.exit(main(runner=run_instance, description=__doc__))
