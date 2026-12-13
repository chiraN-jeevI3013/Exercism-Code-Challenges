let hoursPerDay: Double = 8
let billableDaysInAMonth: Int = 22

func dailyRateFrom(hourlyRate: Int) -> Double {
  return Double(hourlyRate) * hoursPerDay
}

func getDiscountedCost(_ originalRate: Double, discount: Double) -> Double {
  return originalRate * (1.0 - discount / 100)
}

func monthlyRateFrom(hourlyRate: Int, withDiscount discount: Double) -> Double {
  let standardMonthlyRate = dailyRateFrom(hourlyRate: hourlyRate) * Double(billableDaysInAMonth)
  return getDiscountedCost(standardMonthlyRate, discount: discount)
}

func workdaysIn(budget: Double, hourlyRate: Int, withDiscount discount: Double) -> Double {
  let totalCostPerDayBeforeDiscount = dailyRateFrom(hourlyRate: hourlyRate)
  let totalDiscountedRatePerDay: Double = getDiscountedCost(totalCostPerDayBeforeDiscount, discount: discount)
  return (budget / totalDiscountedRatePerDay).rounded(.down)
}
