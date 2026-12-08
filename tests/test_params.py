from builder.params import Params


def test_params_instances_are_isolated():
    """默认参数不能是共享可变对象，否则上一个接口的 query 会泄漏到下一个接口。"""
    first = Params()
    first.add_param("publish_video_strategy_type", "2")

    second = Params()
    assert second.get() == {}
    assert "publish_video_strategy_type" not in second.get()


def test_params_copy_explicit_mapping():
    source = {"aid": "6383"}
    params = Params(source)
    params.add_param("tag_id", "")
    assert source == {"aid": "6383"}
    assert params.get() == {"aid": "6383", "tag_id": ""}
