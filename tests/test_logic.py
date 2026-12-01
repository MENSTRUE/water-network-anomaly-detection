from pathlib import Path
import sys
import numpy as np
import pandas as pd
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'backend'))
from app import score_sensor_dataframe, parse_csv, app, MAX_POINTS

class Regression:
    def predict(self, x):
        return np.full(len(x), 25.594)
class FakeIF:
    def decision_function(self, x):
        return -np.zeros(len(x))

def fake_models():
    sensors = [f'SCADA_Pressures__n{i}' for i in range(37)]
    feats = [s + '__delta5m' for s in sensors] + [s + '__dev_prior_hour' for s in sensors]
    return {'regression':{'features':sensors,'feature_mode':'base','model':Regression()},
            'robust':{'feature_names':feats,'median':np.zeros(74),'scale_mad':np.ones(74),'threshold':100},
            'isolation':{'feature_names':feats,'model':FakeIF(),'threshold':1}}

def make_df(n=13):
    d = pd.DataFrame(np.ones((n,37)), index=pd.date_range('2019-01-01', periods=n, freq='5min'))
    d.columns = fake_models()['regression']['features']
    return d

@pytest.fixture(autouse=True)
def mock_models(monkeypatch):
    monkeypatch.setattr('app.get_models', fake_models)

def test_13_samples_one_prediction():
    result=score_sensor_dataframe(make_df(13))
    assert len(result['series'])==1
    assert result['series'][0]['estimated_leakage_m3h']==25.594
    assert not result['series'][0]['isolation_alert']

def test_12_samples_not_enough():
    with pytest.raises(ValueError,match='13'):
        score_sensor_dataframe(make_df(12))

def test_gap_rejected():
    df=make_df(13)
    df.index=pd.DatetimeIndex(list(df.index[:12])+[df.index[-1]+pd.Timedelta(minutes=5)])
    with pytest.raises(ValueError,match='5 minutes'):
        score_sensor_dataframe(df)

def test_missing_sensor_rejected():
    with pytest.raises(ValueError,match='schema mismatch'):
        score_sensor_dataframe(make_df().drop(columns=[make_df().columns[0]]))

def test_non_finite_rejected():
    df=make_df(); df.iloc[3,3]=float('nan')
    with pytest.raises(ValueError,match='finite'):
        score_sensor_dataframe(df)

def test_robust_score_matches_formula():
    df=make_df(); df.iloc[-1,0]=4.0
    result=score_sensor_dataframe(df)
    assert abs(result['series'][0]['robust_score']-3.0)<1e-9

def test_csv_parses_timestamps():
    content=b'timestamp,n1\n2019-01-01 00:00,10\n2019-01-01 00:05,11\n'
    result=parse_csv(content,'SCADA_Pressures')
    assert result.shape==(2,1)
    assert result.columns.tolist()==['SCADA_Pressures__n1']

def test_too_many_points():
    with pytest.raises(ValueError,match='Maximum'):
        score_sensor_dataframe(make_df(MAX_POINTS+1))
