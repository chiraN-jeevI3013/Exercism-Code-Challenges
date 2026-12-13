let hoursPerDay: Double = 8
let standardDiscountRate: Double = 25.0
let billableDaysInAMonth: Int = 22

func dailyRateFrom(hourlyRate: Int) -> Double {
  return Double(hourlyRate) * hoursPerDay
}

func getDiscountedCost(originalRate: Double, discount: Double) -> Double {
  return originalRate - (originalRate * discount / 100)
}

func monthlyRateFrom(hourlyRate: Int, withDiscount discount: Double) -> Double {
  let standardMonthlyRate = dailyRateFrom(hourlyRate: hourlyRate) * Double(billableDaysInAMonth)
  return getDiscountedCost(originalRate: standardMonthlyRate, discount: discount)
}

func workdaysIn(budget: Double, hourlyRate: Int, withDiscount discount: Double) -> Double {
  let totalCostPerDayBeforeDiscount = dailyRateFrom(hourlyRate: hourlyRate)
  let totalDiscountedRatePerDay: Double = getDiscountedCost(originalRate: totalCostPerDayBeforeDiscount, discount: discount)
  return (budget / totalDiscountedRatePerDay).rounded(.down)
}
