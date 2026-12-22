"""Compute binary classification metrics from a confusion matrix."""
def metrics(actual, predicted):
    tp=sum(a==1 and p==1 for a,p in zip(actual,predicted)); tn=sum(a==0 and p==0 for a,p in zip(actual,predicted))
    fp=sum(a==0 and p==1 for a,p in zip(actual,predicted)); fn=sum(a==1 and p==0 for a,p in zip(actual,predicted))
    return tp,tn,fp,fn,(tp+tn)/len(actual)*100
if __name__ == "__main__":
    actual=[1,0,1,1,0,0,1,0]; predicted=[1,0,0,1,1,0,1,0]
    tp,tn,fp,fn,accuracy=metrics(actual,predicted)
    print(f"TP={tp}, TN={tn}, FP={fp}, FN={fn}")
    print(f"Accuracy = {accuracy:.2f}%")
