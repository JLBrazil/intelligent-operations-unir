import unittest
from analytics import load,calculate
class Tests(unittest.TestCase):
 def setUp(self): self.d=load(); self.p=dict(metric='incidencias',group='region',region='Todas',sector='Todas',limit=1,order='desc')
 def test_top(self): self.assertEqual(calculate(self.d,self.p).iloc[0].tolist(),['Madrid',197])
 def test_cost(self): self.p.update(metric='coste',group='total'); self.assertAlmostEqual(calculate(self.d,self.p).iloc[0,1],473157.59,places=2)
 def test_sla(self): self.p.update(metric='sla',group='total'); self.assertAlmostEqual(calculate(self.d,self.p).iloc[0,1],65.8333333)
 def test_filter(self): self.p.update(region='Bilbao',group='total'); self.assertEqual(calculate(self.d,self.p).iloc[0,1],55)
 def test_reject(self): self.p.update(metric='ingresos'); self.assertRaises(ValueError,calculate,self.d,self.p)
 def test_empty(self): self.assertRaises(ValueError,calculate,self.d.iloc[:0],self.p)
 def test_down(self): self.p.update(metric='indisponibilidad',group='total'); self.assertAlmostEqual(calculate(self.d,self.p).iloc[0,1],3319.90,places=2)
if __name__=='__main__': unittest.main()
