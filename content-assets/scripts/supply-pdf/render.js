const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.cwd()+'/report.html');await p.waitForTimeout(500);
const ft='<div style="font-family:Arial;font-size:7.5pt;color:#888;width:100%;padding:0 22mm;display:flex;justify-content:space-between"><span>Is Abu Dhabi Overbuilding? · Calum MacLeod</span><span class="pageNumber"></span></div>';
await p.pdf({path:'_cover.pdf',preferCSSPageSize:true,printBackground:true,pageRanges:'1'});
await p.pdf({path:'_body.pdf',preferCSSPageSize:true,printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:ft,pageRanges:'2-'});await b.close()})();
