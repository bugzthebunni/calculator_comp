# ======================
#     Parser
# ======================
import re

def parse_expression(expression):
    """
    این تابع برای بررسی صحت ورودی استفاده میشه. 
    ورودی باید فقط شامل اعداد و عملگرهای مجاز باشه.
    """
    if re.match(r'^[0-9+\-*/().\s]+$', expression):
        return True
    return False


# ======================
#     Evaluator
# ======================
def evaluate_expression(expression):
    """
    این تابع ورودی ریاضی رو ارزیابی می‌کنه و نتیجه رو محاسبه می‌کنه.
    در صورتی که خطای تقسیم بر صفر یا هر خطای دیگه باشه، پیام خطا نمایش داده میشه.
    """
    try:
        result = eval(expression)
        return result
    except ZeroDivisionError:
        return "Error: Division by zero"
    except Exception as e:
        return f"Error: {str(e)}"


# ======================
#     Error Handler
# ======================
def handle_errors(expression):
    """
    این تابع برای مدیریت خطاها طراحی شده.
    ابتدا بررسی می‌کنه که ورودی معتبر هست یا نه و سپس نتیجه یا خطا رو محاسبه می‌کنه.
    """
    try:
        # بررسی صحت ورودی
        if not parse_expression(expression):
            return "Error: Invalid characters in input"
        
        # محاسبه نتیجه
        result = evaluate_expression(expression)
        return result
    except Exception as e:
        return f"Error: {str(e)}"


# ======================
#     State Machine (Optional)
# ======================
class Calculator:
    """
    این کلاس برای انجام عملیات‌های ریاضی مثل جمع، تفریق، ضرب و تقسیم طراحی شده.
    """
    def __init__(self):
        self.result = 0
        self.state = 'idle'

    def process(self, operator, number):
        if operator == '+':
            self.result += number
        elif operator == '-':
            self.result -= number
        elif operator == '*':
            self.result *= number
        elif operator == '/':
            if number == 0:
                return "Error: Division by zero"
            self.result /= number
        return self.result


# ======================
#     IO Functions
# ======================
def get_input():
    """
    این تابع از کاربر ورودی می‌گیره. ورودی می‌تونه شامل عملیات ریاضی یا دستور 'exit' برای خروج باشه.
    """
    expression = input("Enter an expression (or type 'exit' to quit): ")  # از کاربر ورودی بگیر
    return expression

def display_output(output):
    """
    این تابع نتیجه یا خطای محاسبات رو نمایش می‌ده.
    """
    print(f"Result: {output}")


# ======================
#     Main Program
# ======================
if __name__ == "__main__":
    while True:
        expression = get_input()  # گرفتن ورودی از کاربر
        if expression.lower() == 'exit':  # بررسی دستور خروج
            print("Exiting the program.")
            break  # حلقه رو می‌شکونه و برنامه تموم میشه
        result = handle_errors(expression)  # پردازش ورودی و مدیریت خطا
        display_output(result)  # نمایش نتیجه یا پیام خطا


# ======================
#     Test Cases
# ======================
def run_tests():
    test_cases = [
        ("2 + 3", 5),
        ("5 / 0", "Error: Division by zero"),
        ("3 * 4", 12),
        ("(2 + 3) * 4", 20),
        ("2 + abc", "Error: Invalid characters in input"),
        ("5 - 3", 2),
        ("10 / 2", 5),
        ("7 * (5 + 3)", 56),
        ("2 + 2 * 2", 6)
    ]
    
    for expression, expected in test_cases:
        result = handle_errors(expression)
        print(f"Input: {expression}, Expected: {expected}, Got: {result}")
        assert result == expected, f"Test failed for {expression}. Expected {expected}, but got {result}."
    
    print("All tests passed successfully!")

# Uncomment this line to run tests
# run_tests()

