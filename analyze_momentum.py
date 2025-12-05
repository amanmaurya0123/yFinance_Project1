import pandas as pd

def analyze_momentum():
    data = pd.read_pickle("intraday_data.pkl")
    results=[]

    for sym, df in data.items():
        try:
            p930 = df.loc[df.index.indexer_at_time("09:30")]["Close"].iloc[-1]
            p1030 = df.loc[df.index.indexer_at_time("10:30")]["Close"].iloc[-1]
            v930 = df.loc[df.index.indexer_at_time("09:30")]["Volume"].iloc[-1]
            v1030 = df.loc[df.index.indexer_at_time("10:30")]["Volume"].iloc[-1]

            pchg = ((p1030-p930)/p930)*100
            vchg = ((v1030-v930)/v930)*100 if v930>0 else 0
            momentum = pchg*vchg

            results.append({
                "Symbol":sym,
                "Price Change %":round(pchg,2),
                "Volume Change %":round(vchg,2),
                "Momentum Score":round(momentum,2)
            })
        except:
            pass

    dfout = pd.DataFrame(results).sort_values("Momentum Score", ascending=False)
    dfout.to_csv("momentum_results.csv",index=False)
    print(dfout)

if __name__=="__main__":
    analyze_momentum()
