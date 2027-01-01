def main():
    var candies = 7
    var friends = 2
    var each = candies / friends
    var left_over = candies % friends
    var exact = Float64(candies) / Float64(friends)
    print(each, left_over, exact)
