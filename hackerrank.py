N=int(input("Enter the number of scores: "))
scores=list(map(int,input("Enter the scores").split()))
scores=list(set(scores))#removes the duplicate value
scores.sort()
print("The runners are",scores[-2])