"""python mesin/mix.py ep03 -> build/ep03/mix.wav"""
import os,sys,runpy,pathlib
M=pathlib.Path(__file__).parent; os.environ["EP"]=sys.argv[1]; sys.path.insert(0,str(M)); runpy.run_path(str(M.parent/sys.argv[1]/"mix.py"))
