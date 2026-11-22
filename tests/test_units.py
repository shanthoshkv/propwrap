"""SI unit converters."""

from propwrap.units import (
    G0,
    bar_to_pa,
    convert,
    g_cm3_to_kg_m3,
    isp_s_to_ve_m_s,
    pa_to_bar,
    resolve_pressure_pa,
)


def test_pressure_roundtrip() -> None:
    assert abs(pa_to_bar(bar_to_pa(70)) - 70) < 1e-9
    assert abs(convert(70, "bar", "Pa") - 7e6) < 1e-3
    assert abs(convert(7, "MPa", "bar") - 70) < 1e-9


def test_density() -> None:
    assert abs(g_cm3_to_kg_m3(0.81) - 810) < 1e-9
    assert abs(convert(810, "kg/m3", "g/cm3") - 0.81) < 1e-9


def test_isp_to_ve() -> None:
    assert abs(isp_s_to_ve_m_s(100) - 100 * G0) < 1e-9
    assert abs(convert(100, "s", "m/s") - 100 * G0) < 1e-6


def test_resolve_pressure() -> None:
    assert resolve_pressure_pa(pc_bar=70) == bar_to_pa(70)
    assert resolve_pressure_pa(pc_mpa=7) == 7e6
    assert resolve_pressure_pa(pc=5e6) == 5e6


def test_performance_si_fields() -> None:
    from propwrap import Mixture

    r = Mixture("RP-1", "LOX", apply_cryo_defaults=False).evaluate(
        of=2.56, pc_bar=70, eps=20
    )
    assert abs(r.pc_pa - 7e6) < 1
    assert r.bulk_density_kg_m3 is not None and r.bulk_density_kg_m3 > 500
    assert r.ve_vac_shifting > 1000
    assert r.chamber is not None and r.chamber.pressure_pa > 1e6


def test_temperature_to_kelvin() -> None:
    import pytest

    assert convert(0, "C", "K") == 273.15
    assert convert(32, "F", "K") == pytest.approx(273.15)
    assert convert(491.67, "R", "K") == pytest.approx(273.15)


def test_temperature_roundtrip() -> None:
    import pytest

    for k in (1.0, 273.15, 3500.0):
        for u in ("C", "F", "R"):
            assert convert(convert(k, "K", u), u, "K") == pytest.approx(k)


def test_temperature_direct_pairs() -> None:
    import pytest

    assert convert(100, "C", "F") == pytest.approx(212.0)
    assert convert(212, "F", "C") == pytest.approx(100.0)
    assert convert(0, "C", "R") == pytest.approx(491.67)
    assert convert(32, "F", "R") == pytest.approx(491.67)
    assert convert(491.67, "R", "F") == pytest.approx(32.0)


def test_temperature_unsupported() -> None:
    import pytest

    with pytest.raises(ValueError):
        convert(1, "bar", "K")
