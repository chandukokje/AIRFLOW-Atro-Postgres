import pytest
from unittest.mock import patch, MagicMock
from dags.etlweather import extract_weather_data, transform_weather_data, load_weather_data

# -------------------------------
# Test: extract_weather_data
# -------------------------------

@patch('Dag.etlweather.HttpHook')
def test_extract_weather_data_success(mock_http_hook):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        'current_weather': {
            'temperature': 15.0,
            'windspeed': 3.5,
            'winddirection': 270,
            'weathercode': 2
        }
    }
    mock_http_hook.return_value.run.return_value = mock_response

    result = extract_weather_data().execute()
    assert 'current_weather' in result
    assert result['current_weather']['temperature'] == 15.0


@patch('Dag.etlweather.HttpHook')
def test_extract_weather_data_failure(mock_http_hook):
    mock_response = MagicMock()
    mock_response.status_code = 500
    mock_http_hook.return_value.run.return_value = mock_response

    with pytest.raises(Exception, match="Failed to fetch the data"):
        extract_weather_data().execute()

# -------------------------------
# Test: transform_weather_data
# -------------------------------

def test_transform_weather_data_valid_input():
    input_data = {
        "current_weather": {
            "temperature": 20.5,
            "windspeed": 5.2,
            "winddirection": 180,
            "weathercode": 3
        }
    }

    result = transform_weather_data().execute(weather_data=input_data)
    assert result['temperature'] == 20.5
    assert result['windspeed'] == 5.2
    assert result['winddirection'] == 180
    assert result['weathercode'] == 3

# -------------------------------
# Test: load_weather_data
# -------------------------------

@patch('Dag.etlweather.PostgresHook')
def test_load_weather_data_executes_sql(mock_pg_hook):
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conn.cursor.return_value = mock_cursor
    mock_pg_hook.return_value.get_conn.return_value = mock_conn

    test_data = {
        'latitude': '51.5074',
        'longitude': '-0.1278',
        'temperature': 22.0,
        'windspeed': 4.5,
        'winddirection': 90,
        'weathercode': 1
    }

    load_weather_data().execute(transformed_data=test_data)

    assert mock_cursor.execute.call_count == 2
    mock_conn.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
