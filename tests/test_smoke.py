import satellite_portfolio as s_p


def test_module_name():
    module_to_load = "satellite_portfolio"
    assert module_to_load == s_p.__name__
