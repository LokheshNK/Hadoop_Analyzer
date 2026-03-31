from mrjob.job import MRJob

class DeptAnalysis(MRJob):
    def mapper(self, _, line):
        if line.startswith("RollNo"):
            return
        cols = line.strip().split(",")
        dept = cols[2]
        pct  = float(cols[10])   # Percentage column index 10
        yield dept, pct

    def reducer(self, dept, pcts):
        pcts = list(pcts)
        yield dept, {
            "avg": round(sum(pcts) / len(pcts), 2),
            "count": len(pcts),
            "max": max(pcts),
            "min": min(pcts)
        }

if __name__ == "__main__":
    DeptAnalysis.run()
