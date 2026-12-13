let birthday: String = "Birthday"

let valentine: String = "Valentine's Day"

let anniversary: String = "Anniversary"

let space: Character = " "

let exclamation: Character = "!"

let signBasePrice: Int = 20

let additionalCharacterCost = 2

func buildSign(for occasion: String, name: String) -> String {
  return "Happy" + String(space) + occasion + String(space) + name + String(exclamation)
}

func graduationFor(name: String, year: Int) -> String {
  var result: String = "Congratulations" + String(space) + name + String(exclamation)
  result += "\nClass of" + String(space) + String(year)
  return result
}

func costOf(sign: String) -> Int {
  return signBasePrice + additionalCharacterCost * sign.count
}
