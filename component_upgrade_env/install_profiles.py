"""Supplier-specific links for the twelve locked installation images."""
from .core import REQUIRES


LOCKFILE = {name: min(versions) for name, versions in REQUIRES.items()}
PARENTS = {name: tuple(REQUIRES[name][version]) for name, version in LOCKFILE.items()}

# Direct providers of Layout, PDF, Screen and Raster, respectively. All other
# links and the public package catalog are shared across suppliers.
PROVIDERS = {
    "CU01": ("Text", "Layout", "Text", "Glyph"),
    "CU02": ("Text", "Layout", "Layout", "Glyph"),
    "CU03": ("Text", "Layout", "Raster", "Font"),
    "CU04": ("Text", "Layout", "Glyph", "PDF"),
    "CU05": ("Text", "Layout", "Raster", "Text"),
    "CU06": ("Text", "Layout", "Font", "Layout"),
    "CU07": ("Text", "Raster", "Layout", "Layout"),
    "CU08": ("Text", "Raster", "Text", "Layout"),
    "CU09": ("Font", "Layout", "Text", "PDF"),
    "CU10": ("Font", "Raster", "Layout", "Text"),
    "CU11": ("Font", "Layout", "PDF", "Text"),
    "CU12": ("Font", "Layout", "Raster", "Text"),
}
INSTANCES = tuple(PROVIDERS)
GRAPHS = {}
CONTRACTS = {}
for instance, providers in PROVIDERS.items():
    graph = PARENTS.copy()
    for component, provider in zip(("Layout", "PDF", "Screen", "Raster"), providers):
        graph[component] = (provider,)
    GRAPHS[instance] = graph
    CONTRACTS[instance] = {
        name: {LOCKFILE[name]: {p: [LOCKFILE[p]] for p in inputs}}
        for name, inputs in graph.items()
    }


def instance_of(order):
    return order["work_order_id"].split("-", 1)[0]
