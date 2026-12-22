"""Illustrate bias and variance using polynomial models of varying degree."""
import random
def fit_predict(degree, train, x):
    # Least-squares polynomial fit via normal equations and Gaussian elimination.
    matrix = [[sum(t**(i+j) for t,_ in train) for j in range(degree+1)] + [sum(y*t**i for t,y in train)] for i in range(degree+1)]
    n = degree+1
    for i in range(n):
        pivot = max(range(i,n), key=lambda r: abs(matrix[r][i])); matrix[i],matrix[pivot] = matrix[pivot],matrix[i]
        if abs(matrix[i][i]) < 1e-12: return sum(y for _,y in train)/len(train)
        scale = matrix[i][i]; matrix[i] = [v/scale for v in matrix[i]]
        for r in range(n):
            if r != i:
                f = matrix[r][i]; matrix[r] = [a-f*b for a,b in zip(matrix[r],matrix[i])]
    return sum(matrix[i][-1]*x**i for i in range(n))
if __name__ == "__main__":
    random.seed(2); test = [(x/10, (x/10)**2) for x in range(11)]
    for degree in (1,2,5,9):
        errors=[]
        for _ in range(20):
            train=[(x/10, (x/10)**2 + random.gauss(0,.12)) for x in range(11)]
            errors.append(sum((fit_predict(degree,train,x)-y)**2 for x,y in test)/len(test))
        print(f"Degree {degree}: mean test MSE = {sum(errors)/len(errors):.4f}")
