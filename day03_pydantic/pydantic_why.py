 #from pydantic._internal import _namespace_utils

# def insert_patient_data(name: str, age: int): #as a developer the name should be in string and age should be in integer

#     if type(name) == str and type(age) == int:
#         if age < 0: #data validation
#             raise ValueError('age cant be negative')
#         else:
#             print(name)
#             print(age)
#             print('inserted into database')
#     else:
#         raise TypeError('Incorrect data type')

# insert_patient_data('anshul', 22)

# def update_patient_data(name: str, age: int): #as a developer the name should be in string and age should be in integer

#     if type(name) == str and type(age) == int:
#         if age < 0: #data validation
#             raise ValueError('age cant be negative')
#         else:
#             print(name)
#             print(age)
#             print('updated')
#     else:
#         raise TypeError('Incorrect data type')

# update_patient_data('anshul', 22)#


# from pydantic import BaseModel # pydantic model in which we have defined our schema
# from typing import List, Optional
# class Patient(BaseModel):
#     name : str
#     age : int #after this add new feild
#     weight : float
#     allergies : Optional[List[str]] = None
#     contact_details : dict[str, str]
# def insert_patient_data(patient: Patient): #type validation is happening in this code

#     print(patient.name)
#     print(patient.age)
#     print('inserted')

# def update_patient_data(patient: Patient): #type validation is happening in this code

#     print(patient.name)
#     print(patient.age)
#     print(patient.weight)
#     print(patient.allergies)
#     print('updated')

# patient_info = {'name': 'anshul', 'age' : 22, 'weight' : 60.3, 'contact_details': {'email': 'abc@gmail.com', 'phone': '2345678901'}}

# patient1 = Patient(**patient_info)  #object
# update_patient_data(patient1)

# Data validation ---

# from pydantic import BaseModel, EmailStr, AnyUrl, Field
# from typing import List, Optional, Dict, Annotated
# class Patient(BaseModel):
#     name : Annotated[str, Field(max_length=50, title='Name of the patient', 
#     description='Give the name of the patient in less than 50 chars', examples=['Nitish', 'Amit'])]
#     email : EmailStr
#     linkedin_url : AnyUrl
#     age : int = Field(gt=0, lt=110)
#     weight : float = Field(gt=0)
#     allergies : Optional[List[str]] = None
#     contact_details : dict[str, str]
# def insert_patient_data(patient: Patient): #type validation is happening in this code

#     print(patient.name)
#     print(patient.age)
#     print('inserted')

# def update_patient_data(patient: Patient): #type validation is happening in this code

#     print(patient.name)
#     print(patient.age)
#     print(patient.weight)
#     print(patient.allergies)
#     print(patient.linkedin_url)
#     print('updated')

# patient_info = {'name': 'anshul', 'age' : 22, 'weight' : 60.3, 
# 'contact_details': { 'phone': '2345678901'},'email': 'abc@gmail.com',
# 'linkedin_url' : 'https://www.linkedin.com/in/anshul-sharma0/'}

# patient1 = Patient(**patient_info)  #object
# update_patient_data(patient1)


