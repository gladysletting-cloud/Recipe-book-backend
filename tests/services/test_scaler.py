from app.services.scaler import scale_quantity


def test_scale_quantity():
    assert scale_quantity(2, 2, 4) == 4.0
    assert scale_quantity(None, 2, 4) is None
