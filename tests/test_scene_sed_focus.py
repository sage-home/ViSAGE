"""Focus, Isolate and HD hide galaxies on a lightcone's photometry layer too."""

import numpy as np

from visage.scene.scene import Scene


class _Layer:
    def __init__(self):
        self._focus_mask = None
        self._outside = None

    def set_focus_mask(self, mask):
        self._focus_mask = mask

    set_mask = set_focus_mask

    def set_outside(self, inside):
        self._outside = inside


class _Model:
    def __init__(self, sed=True):
        self.galaxy_layer = _Layer()
        self.halo_layer = _Layer()
        if sed:
            self.sed_layer = _Layer()


def _scene(*models):
    s = Scene.__new__(Scene)
    s._models = {str(i): m for i, m in enumerate(models)}
    s._refit_clipping = lambda: None
    return s


def test_focus_mask_reaches_the_photometry_layer():
    cone, box = _Model(), _Model(sed=False)
    s = _scene(cone, box)
    hidden = np.zeros(5, dtype=bool)  # HD: every normal galaxy hidden
    inside = np.array([True, False, True, False, True])
    cone.galaxy_layer.set_mask(hidden)
    cone.galaxy_layer.set_outside(inside)
    s._mirror_focus_to_sed(cone.galaxy_layer)
    assert cone.sed_layer._focus_mask is hidden
    assert cone.sed_layer._outside is inside


def test_clear_focus_clears_the_photometry_layer():
    cone = _Model()
    cone.sed_layer.set_mask(np.zeros(3, dtype=bool))
    cone.sed_layer.set_outside(np.ones(3, dtype=bool))
    s = _scene(cone)
    s.clear_focus()
    assert cone.sed_layer._focus_mask is None
    assert cone.sed_layer._outside is None
