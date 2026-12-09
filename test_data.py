#this file will just be used to test the functions in expenseTracker.py
from expenseTracker import validate_json_data, create_data_file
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




#testting validate_json_data

@pytest.mark.parametrize(
        'given_data',
        [
            {'expenses':[
                {"activity": "study",
                 "location": "home",
                 "value": 0,
                 "category": "self learning",
                 "date": 2/8/2026}],
            'budget': 100,},

            {'expenses':[
                {"activity": "study",
                 "category": "self learning",
                 "date": 2/8/2026}],
            'budget': 100,},

            {'expenses':[
                {"activity": "study",
                 "value": 0,
                 "category": "self learning",
                 "date": 2026}],
            'budget': 100,},

            
            


        ],ids=['invalid key -> location', 'missing key -> value', 'invalid date'])

def test_validate_json_data_is_False(given_data):
    assert validate_json_data(given_data) is False
        
        

#testing create_data_file

def test_create_data_file_writes_expenses_and_budget(tmp_path, sample_data):
    file_path = tmp_path / "test.json"

    create_data_file(sample_data['expenses'], sample_data['budget'], file_path)


    with open(file_path, "r", encoding='utf-8') as file:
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

