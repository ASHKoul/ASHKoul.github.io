import unittest
from unittest.mock import patch
import sync_papers as m
from check_public import check


class Gate(unittest.TestCase):
    title="Underwater Tracking"
    authors=["Ashwani Koul","Jane Doe"]
    citation="Ashwani Koul, Jane Doe, Underwater Tracking, Example Journal (2026)"

    def test_exact(self):
        m.check_sources(self.citation,self.title,self.authors,2026)

    def test_disagree(self):
        for title,authors,year in [(self.title,self.authors[::-1],2026),(self.title,["A. Koul"],2026),
                                   ("Underwater",self.authors,2026),(self.title,self.authors,2025)]:
            with self.assertRaises(m.Review):
                m.check_sources(self.citation,title,authors,year)

    def test_private(self):
        for text in ["name@example.org","tel:+12345678","/home/name/file","ghp_"+"q"*40]:
            with self.assertRaises(ValueError):
                check(text,True)
        for text in ["<img>","name@example.org","{{ site.title }}","unverified.example.org","confidential","withdrawn"]:
            with self.assertRaises(m.Review):
                m.safe(text)

    def test_upgrade(self):
        draft=([2026,1],self.title,self.authors,"Preprints","arXiv:2601.12345","","2601.12345")
        paper=([2026,2],self.title,self.authors,"Journal Papers","Example Journal","10.1234/example","2601.12345")
        old=m.sync([], [draft])
        with patch.object(m,"preprint",return_value=(self.title,self.authors,[2026,1])):
            new=m.sync(old,[paper])
            self.assertEqual(len(new),1)
            self.assertEqual(new[0]["scene"],old[0]["scene"])
            self.assertEqual(new,m.sync(new,[draft,paper]))
        with self.assertRaises(m.Review):
            m.sync(old,[paper[:-1]+("",)])
        with self.assertRaises(m.Review):
            m.sync(old,[([2026,2],"Underwater Tracking 2",*paper[2:])])


if __name__=="__main__":
    unittest.main()
