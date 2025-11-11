@pytest.mark.e2e
def test_calculator_add(page, fastapi_server):
    page.goto('http://localhost:8000')
    page.fill('#a', '10')
    page.fill('#b', '5')
    page.click('button:text("Add")')
    actual_result = page.inner_text('#result')
    print(f"Actual result for addition: {actual_result}")
    assert actual_result == 'Calculation Result: 15', "Addition result is incorrect."

@pytest.mark.e2e
def test_calculator_divide_by_zero(page, fastapi_server):
    page.goto('http://localhost:8000')
    page.fill('#a', '10')
    page.fill('#b', '0')
    page.click('button:text("Divide")')
    actual_result = page.inner_text('#result')
    print(f"Actual result for division by zero: {actual_result}")
    assert actual_result == 'Error: Cannot divide by zero!', "Division by zero error message is incorrect."