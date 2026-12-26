import pandas as pd

import gradio as gr
from gradio.components.dataframe import DataframeData


def test_missing_pandas_dates_are_postprocessed_as_null():
    df = pd.DataFrame(
        {
            "date": pd.Series(pd.to_datetime(["2026-12-02", None], utc=True)),
            "id": ["0007", "0008"],
        }
    )
    for value in (df, df.style):
        component = gr.Dataframe(datatype=["date", "str"])
        output = component.postprocess(value).model_dump()
        assert output["data"][1][0] is None
        assert output["data"][1][1] == "0008"


def test_missing_pandas_dates_stay_missing_after_preprocess():
    component = gr.Dataframe(datatype=["date", "str"])
    frame = component.preprocess(
        DataframeData(
            headers=["date", "id"],
            data=[[pd.Timestamp("2026-12-02", tz="UTC"), "0007"], [None, "0008"]],
            metadata=None,
        )
    )
    assert bool(frame["date"].isna().iloc[1])
