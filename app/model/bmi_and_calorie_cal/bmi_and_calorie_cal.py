class BMI:
    def __init__(self, weight_kg: float, height_m: float):
        self.weight_kg = weight_kg
        self.height_m = height_m
    
    def get_bmi_value(self) -> float:
        """Calculate and return BMI value"""
        return round(self.weight_kg / (self.height_m ** 2), 2)
    
    def get_bmi_category(self) -> str:
        """Return BMI category based on calculated value"""
        bmi = self.get_bmi_value()
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal weight"
        elif bmi < 30:
            return "Overweight"
        elif bmi < 35:
            return "Obese (Class I)"
        elif bmi < 40:
            return "Obese (Class II)"
        else:
            return "Obese (Class III)"

class Calorie(BMI):
    def __init__(self, age: int, weight_kg: float, height_m: float, tdee: float, gender: int):
        # Call parent class constructor
        super().__init__(weight_kg, height_m)
        self.age = age
        self.tdee = tdee
        self.gender = gender
    
    def calculate_bmr(self) -> float:
        """Calculate Basal Metabolic Rate using Mifflin-St Jeor Equation"""
        # BMR = 10 × weight(kg) + 6.25 × height(cm) - 5 × age(years) + gender
        height_cm = self.height_m * 100
        bmr = 10 * self.weight_kg + 6.25 * height_cm - 5 * self.age + self.gender
        return round(bmr, 2)
    
    def calculate_daily_calories(self) -> float:
        """Calculate daily calorie needs based on BMR and TDEE"""
        bmr = self.calculate_bmr()
        daily_calories = bmr * self.tdee
        return round(daily_calories, 0)
    
    def get_activity_level_description(self) -> str:
        """Get human-readable activity level description"""
        activity_levels = {
            1.2: "Sedentary (little or no exercise)",
            1.375: "Lightly Active (light exercise 1-3 days/week)",
            1.55: "Moderately Active (moderate exercise 3-5 days/week)",
            1.725: "Very Active (hard exercise 6-7 days/week)",
            1.9: "Super Active (very hard exercise, physical job)"
        }
        return activity_levels.get(self.tdee, "Unknown activity level")
