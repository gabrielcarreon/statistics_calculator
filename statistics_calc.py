import median, mean, variance, deviation
import math
import os
print("""
+----------------------+
|  STATISTICS CALCULATOR |
+----------------------+

""")

inputs = []
done = False

# Take user inputs
while not done:
    newInput = input("Enter items to calculate\n")
    if newInput == "Done":
        done = True
    else:
         inputs.append(float(newInput))

inputs.sort()

opMean = mean.calc(inputs)
opMedian = median.calc(inputs)
opDeviation = deviation.calc(inputs, opMean)
opVariance = variance.calc(opDeviation)

os.system("cls")
print("Input\n")
print(inputs)
print("----------\n")

print("Mean\n")
print(opMean)
print("----------\n")

print("Median\n")
print(opMedian)
print("----------\n")

print("Deviation\n")
print(opDeviation)
print("----------\n")

print("Variance\n")
print(opVariance)
print("----------\n")


print("Volatility\n")
print(round(math.sqrt(opVariance), 2))
print("----------\n")
