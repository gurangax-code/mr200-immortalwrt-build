'use strict';
'require rpc';
const statusCall=rpc.declare({object:'luci.mr200lte',method:'get_status'});
const signalCall=rpc.declare({object:'luci.mr200lte',method:'get_signal'});
const bandsCall=rpc.declare({object:'luci.mr200lte',method:'get_bands'});
const atCall=rpc.declare({object:'luci.mr200lte',method:'send_at',params:['command']});
function css(){if(document.getElementById('mr200lte-css'))return;let l=E('link',{id:'mr200lte-css',rel:'stylesheet',href:L.resource('mr200lte/mr200lte.css')});document.head.appendChild(l);}
function shell(title,children){css();let t=localStorage.getItem('mr200lte-theme')||'system';document.documentElement.dataset.mrTheme=t;let sel=E('select',{change:e=>{localStorage.setItem('mr200lte-theme',e.target.value);document.documentElement.dataset.mrTheme=e.target.value;}},[E('option',{value:'system'},'System'),E('option',{value:'light'},'Light'),E('option',{value:'dark'},'Dark')]);sel.value=t;return E('div',{class:'mr-app'},[E('header',{class:'mr-topbar'},[E('div',{class:'mr-brand'},[E('b',{class:'mr-logo'},'MR'),E('div',{},[E('strong',{},'MR200 LTE OS'),E('small',{},'ME909s-120 · USB NCM')])]),sel]),E('h2',{class:'mr-title'},title),E('div',{class:'mr-content'},children)]);}
function card(title,body){return E('section',{class:'mr-card'},[E('h3',{},title),...body]);}
function metric(k,v){return E('div',{class:'mr-metric'},[E('small',{},k),E('strong',{},v==null||v===''?'--':String(v))]);}
function note(s){return E('div',{class:'mr-note'},s);}
return {statusCall,signalCall,bandsCall,atCall,shell,card,metric,note};
