import pytest
import json
from expenseTracker import load_data


default = {'expenses': [], 'budget': 0.0}

@pytest.fixture()
def data_file(tmp_path):
    return tmp_path / "data.json"


@pytest.fixture()
def sample_data():
    return {
        "expenses": [
              {
            "activity": "swim",
            "value": 23,
            "category": "entertainment",
            "date": "2/8/2024"
        }
        ],
        "budget":100}
    
def test_valid_file_is_loaded(data_file, sample_data):
    data_file.write_text(json.dumps(sample_data))

    assert load_data(data_file) == sample_data 



def test_missing_file_returns_default(data_file):
    assert load_data(data_file) == default


@pytest.mark.parametrize('content', ['', ' ', '\n'], ids=['empty', 'space', 'paragraph'])
def test_blank_file_returns_default(data_file, content):
    data_file.write_text(content, encoding='utf-8')

    assert load_data(data_file) == default






@pytest.mark.parametrize('content', ['{my dict', '{', 'not json'], ids=['not closed brackets', 'empty non closed brackets', 'text'])
def test_malformed_json_exists(data_file, content):
    data_file.write_text(content, encoding='utf-8')

    with pytest.raises(SystemExit, match='wrong format'):
        load_data(data_file)


@pytest.mark.parametrize('given_data', [[], True, None, 42, 'this is a string'], ids=['empty list', 'bool', 'null', 'number', 'string'])
def test_top_level_is_not_an_object(data_file, given_data):
    data_file.write_text(json.dumps(given_data), encoding='utf-8')

    with pytest.raises(ValueError, match='invalid data'):
        load_data(data_file)


@pytest.mark.parametrize(
    'given_data',
    [
        {'budget': 100},
        {'expenses': [{}], 'budget': 100},
    ],
    ids=['no-expenses-key', 'empty-expense'],
)
def test_incomplete_data_is_rejected(data_file, given_data):
    data_file.write_text(json.dumps(given_data), encoding='utf-8')

    with pytest.raises(ValueError, match='invalid data'):
        load_data(data_file)



@pytest.mark.parametrize(
    'given_data',
    [
        {'expenses':23,
         'budget': 100},

        {'expenses':["study", "work"],
          'budget': 100},

        {'expenses': [{
            "activity": "swim",
            "value": 23,
            "category": False,
            "date": "2/8/2024"}],
         'budget':100},

        {'expenses': [{
            "activity": "swim",
            "value": 23,
            "category": "sport",
            "date": "2/8/2024"}],
         'budget': True}
        
            
                

    ], 
    ids=['uncompleted_expenses', 'list_of_expenses', 'bool_category', 'bool_budget']
)
def test_valid_json_invalid_data(data_file, given_data):
    data_file.write_text(json.dumps(given_data), encoding='utf-8')


    with pytest.raises(ValueError, match='invalid data'):
        load_data(data_file)





















