#this file will just be used to test the functions in expenseTracker.py
from expenseTracker import validate_json_data, load_data, create_data_file
import pytest 
import json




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




@pytest.mark.parametrize(
        ('content','create_file', 'expected_result', 'special_result'),[
            pytest.param("sample", True, 'loaded',False, id='normal'),
            pytest.param("", False, {"expenses" : [], "budget": 0.0},False, id='File does not exist'),
            pytest.param("", True, {"expenses" : [], "budget": 0.0},False, id='empty file'),
            pytest.param('{"budget":100',True,SystemExit,True ,id='malformed json file'),
            pytest.param('missing_data_sample', True, ValueError, True, id='missing expenses'),
            pytest.param("[]", True, ValueError, True, id='json list'),
            pytest.param('"this is a string"', True, ValueError, True, id='json string'), 
            pytest.param("12", True, ValueError, True, id='json int/float'),
            pytest.param("null", True, ValueError, True, id='json in null'),
            pytest.param("true", True, ValueError, True, id='json is bool')


        ]
)
def test_load_data(tmp_path,content, create_file, expected_result,special_result ,sample_data):
    file = tmp_path / ".json"
    if create_file:
        if content == 'sample':
            content = json.dumps(sample_data)

        elif content == 'missing_data_sample':
            sample_data["expenses"][0] = {}
            content = json.dumps(sample_data)
  


        file.write_text(content, encoding="utf-8")

        if expected_result == 'loaded':
            expected_result = json.loads(content)
    if special_result:
        with pytest.raises(expected_result):
            load_data(file)

    else:        
        assert load_data(file) == expected_result







#testing create_data_file

def test_create_data_file(tmp_path, sample_data):
    file_path = tmp_path / ".json"

    create_data_file(sample_data['expenses'], sample_data['budget'], file_path)


    with open(file_path, "r") as file:
        seen_file = json.load(file)

    expected ={
        "expenses": sample_data["expenses"],
        "budget": sample_data["budget"]
    }

    assert seen_file == expected
    

@pytest.mark.parametrize(
        ('given_input', 'expected_output'),
        [pytest.param("hello",False , id="Normal"),
        pytest.param(True, False, id='bool'),            
        pytest.param(-50,False, id='Negative'),    
        pytest.param(0,True, id='Zero'),    
        pytest.param(100,True, id='Positive'),]  
                   
)
def test_values(given_input, expected_output, sample_data):
    sample_data["expenses"][0]["value"] = given_input
    assert validate_json_data(sample_data) is expected_output




@pytest.mark.parametrize(
        ('given_input', 'expected_output'),[
            pytest.param("", False, id='Empty'),
            pytest.param(" ", False, id='space empty'), 
            pytest.param("study", True, id='Normal'),
            pytest.param(21, False, id='int'),
        ]
)
def test_category(given_input, expected_output, sample_data):
    sample_data["expenses"][0]["category"] = given_input
    assert validate_json_data(sample_data) is expected_output

def test_json_validator(sample_data):
   
    assert validate_json_data(sample_data) is True

def test_missing_keys(sample_data):
    
   
    del sample_data["expenses"][0]["activity"]
    assert validate_json_data(sample_data) is False



def test_negative_expense_values(sample_data):
   
    sample_data["expenses"][0]["value"] = -10
    assert validate_json_data(sample_data) is False


def test_invalid_dates(sample_data):
   
    sample_data["expenses"][0]["date"] = 20
    assert validate_json_data(sample_data) is False

def test_incorrect_data_types(sample_data):

    sample_data["expenses"][0]["activity"] = 20
    assert validate_json_data(sample_data) is False
        
def test_empty_string_activity(sample_data):
    sample_data["expenses"][0]["activity"] = ""
    assert validate_json_data(sample_data) is False

def test_negative_budget(sample_data):
    
    sample_data["budget"] = -100
    assert validate_json_data(sample_data) is False


def test_nan_expense_value(sample_data):
   
    sample_data["expenses"][0]["value"] = float("nan")
    assert validate_json_data(sample_data) is False


def test_invalid_date_format(sample_data):
    sample_data["expenses"][0]["date"] = "not a date"
    assert validate_json_data(sample_data) is False

def test_expense_value_of_0(sample_data):
    sample_data["expenses"][0]["value"] = 0
    assert validate_json_data(sample_data) is True

def test_budget_of_0(sample_data):
    sample_data["budget"] = 0
    assert validate_json_data(sample_data) is True


def test_empty_expenses(sample_data):
    sample_data["expenses"] = []
    assert validate_json_data(sample_data) is True


def test_activity_with_just_spaces(sample_data):
    sample_data["expenses"][0]["activity"] = "   "
    assert validate_json_data(sample_data) is False

def test_empty_data(sample_data):
    sample_data = {}
    assert validate_json_data(sample_data) is False

