'use strict';
'require view';
'require mr200lte.common as c';
return view.extend({load:function(){return c.bandsCall();},render:function(d){return c.shell(_('Band manager'),[c.note(_('Band locking is disabled until the exact ME909s-120 firmware and supported commands are verified.')),c.card(_('Band control'),[c.metric(_('Status'),'Disabled'),E('p',{},d&&d.reason||'No verified command set.')])]);}});