"""Run with python3 -B -m unittest discover -s tests -v from the repository root."""
import importlib.util
import json
from pathlib import Path
import os
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import unquote

sys.dont_write_bytecode = True
REPO = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get('TEST_BRAND_SKILL') or REPO/'skills'/'premium-brand-studio')
sys.path.insert(0, str(SKILL/'scripts'))
sys.path.insert(0, str(REPO))
import studio
import palette
import install


def write(p,data):
    p.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')


class Quality(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.work = self.base / 'عميل جديد'
        self.addCleanup(self.temp.cleanup)

    def test_frontmatter_and_links(self):
        raw=(SKILL/'SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(raw.startswith('---\nname: premium-brand-studio\ndescription: '))
        self.assertLess(len(raw.splitlines()[2]),1024)
        for page in [SKILL/'SKILL.md',*(SKILL/'references').glob('*.md')]:
            for target in re.findall(r'\]\(([^)]+)\)',page.read_text(encoding='utf-8')):
                if not target.startswith('https://'):
                    self.assertTrue((page.parent/target).is_file(), target)

    def test_exact_counts_and_resume(self):
        for number in (1,2,4,100,103):
            path=self.work/str(number)
            studio.initialize(path,'شركة نقطة',number,'ar')
            _,a,_=studio.audit(path)
            self.assertEqual(len(a['pending']),number)
            self.assertEqual(a['next'],'R001')
            self.assertEqual(len(list(path.glob('R*/route.json'))),number)
            with self.assertRaises(FileExistsError):
                studio.initialize(path,'Other',4,'en')
            self.assertEqual(studio.load(path/'project.json')['count'],number)
        for n in (0,-1,1.2,True):
            with self.assertRaises(ValueError):
                studio.initialize(self.work/'bad','Bad',n,'en')
        self.assertEqual(list(studio.ids(101))[-1],'R101')
        self.assertEqual(list(studio.ids(1000))[-1],'R1000')

    def test_color_thresholds_and_markup(self):
        obj={'colors':{'black':'#000000','white':'#ffffff','edge':'#777777','pass':'#767676','<word>':'#e00000'},
             'pairs':[['black','white','text'],['edge','white','text'],['pass','white','text'],['edge','white','ui']]}
        r=palette.check(obj)
        self.assertEqual(r['pairs'][0]['ratio'],21)
        self.assertEqual([p['passed'] for p in r['pairs']],[True,False,True,True])
        self.assertIsNone(r['colors']['white']['oklch'][2])
        self.assertIn('&lt;word&gt;',palette.board(r))
        self.assertTrue(palette.check(studio.load(SKILL/'assets/palette.json'))['passed'])
        with self.assertRaises(ValueError):
            palette.describe('#BADHEX')
        with self.assertRaises(ValueError):
            palette.check({'colors':obj['colors'],'pairs':[]})

    def test_integrity_and_gallery(self):
        # Synthetic mechanics-only fixtures. No claim of creative quality.
        studio.initialize(self.work,'شركة <ألف>',2,'ar')
        meta=studio.load(self.work/'project.json')
        for part in studio.SHARED:
            meta['shared'][part]=part+'.md'
            (self.work/(part+'.md')).write_text('Test data '+part,encoding='utf-8')
        write(self.work/'project.json',meta)
        for i, route in enumerate(('R001','R002')):
            p=self.work/route
            r=studio.load(p/'route.json')
            r.update(name='اختيار '+str(i),axes={k:k+str(i) for k in studio.AXES},
                     preview='صورة اختبار.svg',reviewed=True,review_note='Fixture')
            (p/r['preview']).write_text(f'<svg xmlns="http://www.w3.org/2000/svg"><circle r="{i+1}"/></svg>')
            write(p/'palette.json',studio.load(SKILL/'assets/palette.json'))
            for k in studio.SECTIONS:
                name=k+'.md'
                (p/name).write_text('test '+k)
                r['files'][k]=[name]
            write(p/'route.json',r)
            if i==0:
                self.assertEqual(studio.audit(self.work)[1]['next'],'R002')
        proj,report,views=studio.audit(self.work)
        self.assertTrue(report['checks_passed'])
        page=studio.gallery(proj,report,views)
        self.assertIn('dir="rtl"',page)
        self.assertIn('&lt;ألف&gt;',page)
        self.assertNotIn('.svg"', ' '.join(re.findall(r'<a [^>]+>',page)))
        self.assertEqual(page.count('<img '), 2)
        for src in re.findall(r'src="([^"]+)"',page):
            self.assertTrue((self.work/unquote(src)).is_file())
        (p/r['preview']).write_bytes((self.work/'R001'/r['preview']).read_bytes())
        r['axes']=studio.load(self.work/'R001'/'route.json')['axes']
        r['files']['launch']=['../project.json']
        write(p/'route.json',r)
        report=studio.audit(self.work)[1]
        self.assertFalse(report['checks_passed'])
        self.assertIn('launch',report['pending']['R002'])
        self.assertIn('duplicate preview of R001',report['pending']['R002'])
        self.assertEqual(report['similar_routes'],[['R002','R001',0]])

    def test_gallery_paths_and_escaped_text(self):
        page = studio.gallery({"brand":"A & B"}, {"requested":2, "checks_passed":True, "pending":{}},
                              [("R001", "<draft>", "R001/test 1.PNG"),
                               ("R002", "Second", "R002/test.SVG")])
        self.assertIn("A &amp; B", page)
        self.assertIn("&lt;draft&gt;", page)
        self.assertEqual(re.findall(r'href="([^"]+)"',page), ["R001/test%201.PNG"])
        self.assertIn('src="R002/test.SVG"',page)
        for path in ("../out", "/outside", "C:/outside", "folder\\file"):
            with self.assertRaises(ValueError):
                studio.file(self.base,path)

    def test_offline_install_destinations(self):
        base=self.base/'brand'
        base.mkdir()
        install.install(SKILL,base,'all',True)
        self.assertFalse(any(base.iterdir()))
        install.install(SKILL,base,'all',False)
        for folder in ('.claude','.agents'):
            p=base/folder/'skills'/'premium-brand-studio'/'SKILL.md'
            self.assertEqual(p.read_bytes(),(SKILL/'SKILL.md').read_bytes())
        with self.assertRaises(FileExistsError):
            install.install(SKILL,base,'claude',False)

    def test_command_line(self):
        def run(script,*args):
            return subprocess.run([sys.executable,'-B',str(SKILL/'scripts'/script),*map(str,args)],
                                  capture_output=True,encoding='utf-8')
        a=run('studio.py','init',self.work,'١٠٠','--brand','Studio','--lang','ar')
        self.assertEqual(a.returncode,0,a.stderr)
        a=run('studio.py','audit',self.work,'--gallery','index.html')
        self.assertEqual(a.returncode,1)
        self.assertEqual(json.loads(a.stdout)['requested'],100)
        self.assertTrue((self.work/'index.html').is_file())
        self.assertEqual(run('studio.py','audit',self.work,'--gallery','../x.html').returncode,2)
        a=run('palette.py',SKILL/'assets'/'palette.json','--html',self.work/'proof.html')
        self.assertEqual(a.returncode,0,a.stderr)
        self.assertTrue((self.work/'proof.html').is_file())


if __name__ == '__main__':
    unittest.main()
