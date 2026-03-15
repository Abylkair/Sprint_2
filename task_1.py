class Case:
    def __init__(self, test_case_id, name, step_description, expected_result):
        self.test_case_id = test_case_id
        self.name = name
        self.step_description = step_description
        self.expected_result = expected_result

    def print_test_case_info(self):
        print(f"ID тест-кейса:  {self.test_case_id}"
              f"\nНазвание: {self.name}"
              f"\nОписание шага: {self.step_description}"
              f"\nОжидаемый результат: {self.expected_result}")

class ExtenedCase(Case):
    def __init__(self, test_case_id, name, step_description, expected_result, precondition: str, environment: str):
        super().__init__(test_case_id, name, step_description, expected_result)
        self.precondition = precondition
        self.environment = environment

    def print_test_case_info(self):
        super().print_test_case_info()
        print(f"Предусловия: {self.precondition}"
              f"\nОкружение: {self.environment}")
        
case = ExtenedCase(
    '1',
    'Наличие кнопки Принять',
    '1. Открыть вкладку прием документов 2. Проверить Наличие Кнопки',
    'Кнопка доступна',
    'Открыть сервис',
    'Яндекс Браузер'
)
case.print_test_case_info()