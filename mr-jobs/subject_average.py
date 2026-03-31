from mrjob.job import MRJob

SUBJECTS = ["Math","Physics","Chemistry","CS","English","DataStructures"]

class SubjectAverage(MRJob):
    def mapper(self, _, line):
        if line.startswith("RollNo"):
            return
        cols = line.strip().split(",")
        for i, subj in enumerate(SUBJECTS):
            yield subj, int(cols[3 + i])   # Math=3, Physics=4, ..., DataStructures=8

    def reducer(self, subject, marks):
        marks = list(marks)
        yield subject, round(sum(marks) / len(marks), 2)

if __name__ == "__main__":
    SubjectAverage.run()
