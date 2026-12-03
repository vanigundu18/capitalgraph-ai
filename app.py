import streamlit as st
from engine import SAMPLE, forecast, can_release
st.set_page_config(page_title='CapitalGraph AI',layout='wide')
st.title('CapitalGraph AI')
st.caption('Infrastructure capital intelligence • synthetic portfolio • no real payments')
if 'verified' not in st.session_state: st.session_state.verified=set(); st.session_state.approved=set(); st.session_state.released=set(); st.session_state.audit=[]
s=st.session_state
budget=25000000000
spent=sum(x.cents for x in SAMPLE if x.id in s.released)
cols=st.columns(3)
for c,label,val in zip(cols,['Approved budget','Committed','Simulated releases'],[budget,sum(x.cents for x in SAMPLE),spent]): c.metric(label,f'${val/100:,.0f}')
st.subheader('Outstanding contractual cash demand')
st.bar_chart({ 'USD': {k:v/100 for k,v in forecast(x for x in SAMPLE if x.id not in s.released).items()} })
st.subheader('Contract evidence and release controls')
for x in SAMPLE:
    with st.expander(f'{x.id} | {x.vendor} | ${x.cents/100:,.0f} | {x.site}', expanded=True):
        st.write(x.clause); st.caption(f'Due {x.due} • Milestone: {x.milestone}')
        if x.id in s.released: st.success('Simulated release recorded'); continue
        if st.checkbox('Verify milestone (demo attestation)',key='v'+x.id): s.verified.add(x.milestone)
        else: s.verified.discard(x.milestone)
        if st.checkbox('Approve obligation (demo attestation)',key='a'+x.id): s.approved.add(x.id)
        else: s.approved.discard(x.id)
        if st.button('Record simulated release',key=x.id,disabled=not can_release(x,s.verified,s.approved,budget-spent)):
            if can_release(x,s.verified,s.approved,budget-spent):
                s.released.add(x.id); s.audit.append({'obligation':x.id,'cents':x.cents,'evidence':x.clause,'milestone':x.milestone}); st.rerun()
st.subheader('Session audit log'); st.json(s.audit)
st.caption('Demo controls are self-attested; no authentication, durable ledger or payment integration.')
