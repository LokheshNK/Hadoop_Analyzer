from mrjob.job import MRJob

class ScoreHistogram(MRJob):
    def mapper(self, _, line):
        if line.startswith("RollNo"):
            return
        cols  = line.strip().split(",")
        pct   = float(cols[10])   # Percentage column index 10
        bucket = int(pct // 10) * 10
        label  = f"{bucket}-{bucket+9}"
        yield label, 1

    def reducer(self, bucket, counts):
        yield bucket, sum(counts)

if __name__ == "__main__":
    ScoreHistogram.run()
