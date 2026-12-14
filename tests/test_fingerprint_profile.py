"""浏览器设备指纹覆盖测试：默认 Windows，Mac 通过 DY_FP_* 整组切换。"""
from __future__ import annotations

import pytest

import utils.fingerprint as fingerprint
from builder.params import Params
from builder.proto import ProtoBuilder
from utils.ab_pure import ABogusPureSigner


MAC_ENV = {
    "DY_FP_UA": ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                 "AppleWebKit/537.36 (KHTML, like Gecko) "
                 "Chrome/158.0.0.0 Safari/537.36"),
    "DY_FP_BROWSER_VERSION": "158.0.0.0",
    "DY_FP_ENGINE_VERSION": "158.0.0.0",
    "DY_FP_PLATFORM": "MacIntel",
    "DY_FP_OS_NAME": "Mac OS",
    "DY_FP_OS_VERSION": "10.15.7",
    "DY_FP_PC_LIBRA_DIVERT": "Mac",
    "DY_FP_SUPPORT_DASH": "0",
    "DY_FP_SEC_CH_UA": ('"Chromium";v="158", "Not.A/Brand";v="24", '
                        '"Google Chrome";v="158"'),
    "DY_FP_SEC_CH_UA_PLATFORM": '"macOS"',
    "DY_FP_ACCEPT_LANGUAGE": "zh-CN,zh;q=0.9",
    "DY_FP_CPU_CORE_NUM": "8",
    "DY_FP_DEVICE_MEMORY": "16",
    "DY_FP_SCREEN_WIDTH": "1440",
    "DY_FP_SCREEN_HEIGHT": "2560",
    "DY_FP_INNER_WIDTH": "1440",
    "DY_FP_INNER_HEIGHT": "2363",
    "DY_FP_OUTER_WIDTH": "1440",
    "DY_FP_OUTER_HEIGHT": "2450",
    "DY_FP_AVAIL_WIDTH": "1440",
    "DY_FP_AVAIL_HEIGHT": "2450",
    "DY_FP_WEBGL_VENDOR": "Google Inc. (Apple)",
    "DY_FP_WEBGL_RENDERER": ("ANGLE (Apple, ANGLE Metal Renderer: Apple M2, "
                             "Unspecified Version)"),
}


@pytest.fixture
def mac_profile(monkeypatch):
    for key, value in MAC_ENV.items():
        monkeypatch.setenv(key, value)
    fingerprint._profile = None
    yield fingerprint.get_profile()
    fingerprint._profile = None


def test_profile_defaults_stay_windows(monkeypatch):
    for key in [*MAC_ENV, "DY_FP_ARCHITECTURE"]:
        monkeypatch.delenv(key, raising=False)
    fingerprint._profile = None
    try:
        profile = fingerprint.get_profile()
        assert profile["platform"] == "Win32"
        assert profile["os_name"] == "Windows"
        assert profile["pc_libra_divert"] == "Windows"
    finally:
        fingerprint._profile = None


def test_profile_mac_overrides_all_device_fields(mac_profile):
    profile = mac_profile
    assert profile["platform"] == "MacIntel"
    assert profile["os_name"] == "Mac OS"
    assert profile["os_version"] == "10.15.7"
    assert profile["pc_libra_divert"] == "Mac"
    assert profile["support_dash"] == "0"
    assert profile["sec_ch_ua_platform"] == '"macOS"'
    assert profile["screen_width"] == "1440"
    assert profile["screen_height"] == "2560"
    assert profile["cpu_core_num"] == "8"
    assert profile["device_memory"] == "16"
    assert profile["accept_language"] == "zh-CN,zh;q=0.9"
    assert profile["geo"] == (1440, 2363, 1440, 2450, 1440, 2450, 1440, 2560)


def test_params_and_proto_use_profile_device_fields(mac_profile):
    params = Params().with_platform()
    assert params.get()["pc_libra_divert"] == "Mac"
    assert params.get()["browser_platform"] == "MacIntel"
    assert params.get()["os_name"] == "Mac OS"
    assert params.get()["os_version"] == "10.15.7"
    assert params.get()["support_dash"] == "0"
    assert params.get()["screen_width"] == "1440"
    assert params.get()["screen_height"] == "2560"

    request = ProtoBuilder.build_normal_request(object(), 100)
    assert request.headers["browser_platform"] == "MacIntel"
    assert request.headers["screen_width"] == "1440"
    assert request.headers["screen_height"] == "2560"


def test_a_bogus_uses_profile_platform_and_geo(mac_profile):
    signer = ABogusPureSigner(fixed=False, ua=mac_profile["ua"])
    assert signer.platform == "MacIntel"
    assert signer.geo == mac_profile["geo"]
