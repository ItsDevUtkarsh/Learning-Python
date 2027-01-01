#Type Casting = the process of converting variable from one data type to another 

first_name = "Utkarsh"
user_age = 16
school_distance_km = 5.10
is_online = True
empty_first_name = ""

print(type(first_name)) #str
print(type(user_age)) #integer
print(type(school_distance_km)) #float
print(type(is_online)) #Boolean

typecasted_school_distance_km = int(school_distance_km)
typecasted_user_age = float(user_age)
typecasted_user_age_in_string = str(user_age)
typecasted_first_name_in_boolean = bool(first_name)
typecasted_empty_first_name_in_boolean = bool(empty_first_name)

print("   ")

print(type(typecasted_school_distance_km))
print(type(typecasted_user_age))
print(type(typecasted_user_age_in_string))
print(type(typecasted_first_name_in_boolean))
print(type(typecasted_empty_first_name_in_boolean))

print("   ")

print(typecasted_empty_first_name_in_boolean)
print(typecasted_first_name_in_boolean)