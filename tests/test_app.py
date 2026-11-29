import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
import app
class EvidenceTraceTests(unittest.TestCase):
    def test_dataset(self):
        self.assertEqual(len(app.DATA),20)
        self.assertEqual(len({x['id'] for x in app.DATA}),20)
        for d in app.DATA:
            self.assertTrue(all(x['status']=='retained' for x in app.score(d['source'],d['attributes'])),d['id'])
    def test_prompt(self):
        self.assertNotIn('SOURCE123',app.prompt_for('SOURCE123','PRIOR','conventional',35))
        self.assertIn('SOURCE123',app.prompt_for('SOURCE123','PRIOR','grounded',35))
    def test_demo(self):
        d=app.DATA[0]; o={'provider':'demo','source':d['source'],'previous':d['source'],'mode':'grounded','words':35,'stage':1,'attributes':d['attributes']}
        self.assertEqual(app.generate(o)['finish'],'SIMULATED')
    def test_gemini_adapter(self):
        d={'provider':'gemini','key':'fake','model':'gemini-test','source':'source','previous':'prior','mode':'grounded','words':35,'stage':1,'attributes':[]}
        with patch('app.load_local_keys', return_value={'GEMINI_API_KEY':'fake','GROQ_API_KEY':'fake'}), patch.dict('os.environ',{},clear=True), patch('app.request_json',return_value={'candidates':[{'content':{'parts':[{'text':'summary'}]},'finishReason':'STOP'}],'usageMetadata':{'totalTokenCount':20},'modelVersion':'gemini-test-v1'}) as m:
            r=app.generate(d);self.assertEqual(r['text'],'summary');self.assertEqual(r['usage']['total'],20);self.assertIn('generateContent',m.call_args.args[0]);self.assertNotIn('fake',str(r))
    def test_groq_adapter(self):
        d={'provider':'groq','key':'fake','model':'text-model','source':'source','previous':'prior','mode':'conventional','words':35,'stage':2,'attributes':[]}
        with patch('app.load_local_keys', return_value={'GEMINI_API_KEY':'fake','GROQ_API_KEY':'fake'}), patch.dict('os.environ',{},clear=True), patch('app.request_json',return_value={'choices':[{'message':{'content':'summary'},'finish_reason':'stop'}],'usage':{'total_tokens':20}}) as m:
            r=app.generate(d);self.assertEqual(r['text'],'summary');self.assertNotIn('ORIGINAL SOURCE',r['prompt']);self.assertIn('chat/completions',m.call_args.args[0])
    def test_missing_key(self):
        with patch.dict('os.environ',{},clear=True), patch('app.load_local_keys',return_value={}):
            with self.assertRaises(ValueError): app.credentials({'provider':'groq','key':'browser-key-not-accepted'})
    def test_local_file(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'.env';p.write_text('GEMINI_API_KEY=local-example\nGROQ_API_KEY="local-groq"\n')
            self.assertEqual(app.load_local_keys(p),{'GEMINI_API_KEY':'local-example','GROQ_API_KEY':'local-groq'})
    def test_environment_precedence(self):
        with patch.dict('os.environ',{'GROQ_API_KEY':'env-key'},clear=True), patch('app.load_local_keys',return_value={'GROQ_API_KEY':'local-key'}):
            self.assertEqual(app.credentials({'provider':'groq','key':'browser-key'}),('groq','env-key'))
    def test_empty_response(self):
        d={'provider':'groq','key':'fake','model':'text-model','source':'source','previous':'prior','mode':'conventional','words':35,'stage':1}
        with patch('app.load_local_keys', return_value={'GEMINI_API_KEY':'fake','GROQ_API_KEY':'fake'}), patch.dict('os.environ',{},clear=True), patch('app.request_json',return_value={'choices':[]}):
            with self.assertRaises(ValueError): app.generate(d)
if __name__=='__main__': unittest.main()
