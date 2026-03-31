from mrjob.job import MRJob

class PassFail(MRJob):
    def mapper(self, _, line):
        if line.startswith("RollNo"):
            return
        cols = line.strip().split(",")
        yield cols[12], 1   # Result column index 12: "Pass" or "Fail"

    def reducer(self, result, counts):
        yield result, sum(counts)

if __name__ == "__main__":
    PassFail.run()
