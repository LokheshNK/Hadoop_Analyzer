from mrjob.job import MRJob

class TopRankers(MRJob):
    def mapper(self, _, line):
        if line.startswith("RollNo"):
            return
        cols = line.strip().split(",")
        yield "rank", (float(cols[10]), cols[0], cols[1], cols[2])  # pct, roll, name, dept

    def reducer(self, _, students):
        top = sorted(students, key=lambda x: -x[0])[:10]
        for rank, (pct, roll, name, dept) in enumerate(top, 1):
            yield rank, {"roll": roll, "name": name, "dept": dept, "pct": pct}

if __name__ == "__main__":
    TopRankers.run()
