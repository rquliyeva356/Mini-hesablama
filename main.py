# 1.Istifadeçi melumatlarinin alinmasi
name = input("Adinizi daxil edin:")
age = int(input("Yasinizi daxil edin:"))
weight = float(input("Cekinizi daxil edin:"))
height = float(input("Boyunuzu daxil edin:"))
hourly_salary = float(input("Saatliq maasinizi daxil edin:"))
worked_hours = float(input("Isledeiyiniz saati daxil edin:"))

# 2.Hesablamalar
current_year = 2026
birth_year = current_year - age

#3.BMI
bmi = weight / (height*height)

#4.MAAS
total_salary = hourly_salary * worked_hours

#5.Neticelerin çapi
print("\n--- ISTIFADECI MELUMATLARI---")
print(f"Ad:{name}")
print(f"Yas:{age}")
print(f"Dogum ili:{birth_year}")
print(f"BMI:{(bmi , 2)}")
print(f"Umumi maas:{total_salary} AZN")

      