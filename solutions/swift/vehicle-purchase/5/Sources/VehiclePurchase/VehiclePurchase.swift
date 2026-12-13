func canIBuy(vehicle: String, price: Double, monthlyBudget: Double) -> String {
  let estimatedMonthlyEMI = price / (12 * 5)
  let stretchedMonthlyBudget = 1.1 * monthlyBudget

  return (monthlyBudget >= estimatedMonthlyEMI) ? "Yes! I'm getting a \(vehicle)"
        : (stretchedMonthlyBudget >= estimatedMonthlyEMI) ? "I'll have to be frugal if I want a \(vehicle)"
        : "Darn! No \(vehicle) for me"
}

func licenseType(numberOfWheels wheels: Int) -> String {
  var typeOfVehicle: String = ""

  if wheels == 2 || wheels == 3 {
    typeOfVehicle = "a motorcycle"
  } else if wheels == 4 || wheels == 6 {
    typeOfVehicle = "an automobile"
  } else if wheels == 18 {
    typeOfVehicle = "a commercial trucking"
  }

  return !typeOfVehicle.isEmpty ? "You will need \(typeOfVehicle) license for your vehicle" 
        : "We do not issue licenses for those types of vehicles"
}

func calculateResellPrice(originalPrice: Int, yearsOld: Int) -> Int {
  return yearsOld < 3 ? (originalPrice * 80 / 100)
      : 3 <= yearsOld && yearsOld < 10 ? (originalPrice * 70 / 100)
      : (originalPrice * 50 / 100)
}
