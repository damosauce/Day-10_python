class employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print('Destructor called, Employee deleted.')
emp1 = employee()
del emp1