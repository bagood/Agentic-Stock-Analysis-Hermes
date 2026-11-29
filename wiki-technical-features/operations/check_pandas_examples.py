# /// script
# requires-python = ">=3.12"
# dependencies = ["pandas", "PyYAML==6.0.3"]
# ///
"""Execute the documented code with synthetic fixtures only; never market data."""
import re,json,tempfile
from pathlib import Path
import pandas as pd
import numpy as np
w=Path('wiki-technical-features');page=w/'wiki/concepts/schema-aware-analysis.md'
blocks=re.findall(r'```python\n(.*?)```',page.read_text(),re.S)
for block in blocks:compile(block,str(page),'exec')
ns={};exec(blocks[0],ns)
prepare=ns['prepare_ticker'];size=90
dates=pd.date_range('2025-01-01',periods=size,freq='B')
raw=pd.DataFrame({'session_label':dates.strftime('%Y-%m-%d'),'RSI Value':np.linspace(30,70,size),'PVO Value':np.sin(np.arange(size)),'Realized Volatility 20D':np.linspace(.1,.3,size),'ADX Strong Trend':np.arange(size)%2,'Foreign Net Intensity 1D':np.cos(np.arange(size))*.02,'Log Return 1D':np.sin(np.arange(size))*.01,'Close':np.arange(size)+100.0})
raw.loc[7,'RSI Value']=np.nan;raw.loc[8,'ADX Strong Trend']=np.nan
requested=list(raw.columns[1:])
with tempfile.TemporaryDirectory(prefix='wiki-pandas-qa-') as temp:
 path=Path(temp)/'SYNTHETIC.csv';raw.to_csv(path,index=False)
 data,failures=prepare(path,'session_label','%Y-%m-%d',requested)
 assert data.index.is_monotonic_increasing and failures.sum()==0
 ns.update({'data':data,'start':dates[20],'end':dates[-1]})
 for block in blocks[1:]:exec(block,ns)
 expected=data['RSI Value']-data['RSI Value'].shift(5)
 pd.testing.assert_series_equal(ns['rsi_change_5'],expected)
 expected_close=data['Close']/data['Close'].shift(5)-1
 pd.testing.assert_series_equal(ns['simple_return_5'],expected_close.loc[dates[20]:])
 assert ns['pair_counts'].iat[0,1]==len(data.loc[dates[20]:])
 # Every documented failure must be explicit, not a silent schema assumption.
 for datecol,req,error in [('absent',requested,KeyError),('session_label',['absent'],KeyError),('session_label',['session_label'],ValueError)]:
  try:prepare(path,datecol,'%Y-%m-%d',req)
  except error:pass
  else:raise AssertionError('missing expected schema error')
 duplicate=pd.concat([raw,raw.iloc[[0]]]);duplicate.to_csv(path,index=False)
 try:prepare(path,'session_label','%Y-%m-%d',requested)
 except ValueError:pass
 else:raise AssertionError('duplicates not rejected')
 invalid=raw.copy();invalid['PVO Value']=invalid['PVO Value'].astype('object');invalid.loc[3,'PVO Value']='invalid';invalid.to_csv(path,index=False)
 converted,bad=prepare(path,'session_label','%Y-%m-%d',requested)
 assert bad['PVO Value']==1 and pd.isna(converted.loc[dates[3],'PVO Value'])
 # Boundary history is retained before filtering; absent raw Close skips conditional calculation.
 assert pd.notna(ns['simple_return_5'].iloc[0])
 ns2={'pd':pd,'data':data.drop(columns='Close'),'start':dates[20],'end':dates[-1]}
 exec(blocks[2],ns2)
 assert 'simple_return_5' not in ns2
result={'passed':True,'pandas_version':pd.__version__,'python_blocks_compiled_and_executed':len(blocks),'fixture':'Synthetic, single-ticker; no actual market data','checks':['Exact field selection','Explicit date field and format','Date sorting and duplicate rejection','Missing-column rejection','Date/indicator separation','Numeric conversion-failure accounting','Missing values retained','Descriptive and grouped operations','RSI subtraction equals diff(5)','Close return equals documented ratio','Earlier history retained before date filtering','Conditional raw Close availability','Paired correlation counts'],'real_data_analysis_executed':False}
(w/'ingestion-reports/pandas-example-check.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
