"""Rule-based loan classifier with precision, recall and F1 evaluation."""
DATA=[(720,50000,1),(650,35000,1),(580,30000,0),(690,25000,1),(610,55000,0),(750,60000,1),(560,20000,0),(640,40000,1)]
def approve(credit_score, income): return int(credit_score >= 620 and income >= 30000)
def evaluate(data):
    tp=sum(y==1 and approve(c,i)==1 for c,i,y in data); fp=sum(y==0 and approve(c,i)==1 for c,i,y in data)
    fn=sum(y==1 and approve(c,i)==0 for c,i,y in data)
    precision=tp/(tp+fp) if tp+fp else 0; recall=tp/(tp+fn) if tp+fn else 0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0
    return precision,recall,f1
if __name__ == "__main__":
    for credit,income,label in DATA: print(f"Credit={credit}, income=${income:,}: {'Approved' if approve(credit,income) else 'Rejected'}")
    p,r,f=evaluate(DATA)
    print(f"Precision={p:.2f}, Recall={r:.2f}, F1-score={f:.2f}")
