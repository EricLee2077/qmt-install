// Offline transport fixture. Keep QMT's injected serve(), parser and pagination.
const Module=require('module'),compile=Module.prototype._compile;
Module.prototype._compile=function(src,name){
 if(name.endsWith('/quark-drive.cjs') && src.includes('return (async function serve(')){
  const pos=src.lastIndexOf('(async()=>{try{await ');
  const match=src.match(/return \((async function serve\([\s\S]+?\n\})\)\(await O\(\),st,kn,s=>(\w+)\(s\),\(b,o\)=>Ap\(b,o\),s=>Cr\(s\)\);/);
  if(!match||pos<0) throw Error('adapter');
  src=src.slice(0,pos)+`
  ;(async()=>{
   if([O,kn,${match[2]},Ap,Cr,st].some(f=>typeof f!=='function'))throw Error('binding');
   const counts={init:0,root:0,pages:0,browser:0};
   const row={fid:'100',file_name:'sample.mkv',file_type:1,size:200};
   const sdk={share:{
    getShareDetail:async({pwd_id})=>{
      counts.root++;
      return {status:0,data:{token_info:{stoken:'mock'+pwd_id},detail_info:{list:[row]}}}
    },
    getSharePageDetail:async({pwd_id,stoken,pdir_fid})=>{
      counts.pages++;
      if(stoken!=='mock'+pwd_id)throw Error('token');
      return {status:0,data:{list:[{...row,fid:pdir_fid}]}}
    }},
    fileBrowser:{listFiles:async()=>({status:0,data:{last_page:true,file_list:[row]}})}};
   await (${match[1]})(sdk,st,async()=>{counts.init++},async()=>{counts.browser++},Ap,async()=>({
    multiGetDownloadUrlByIds:async()=>({status:0,data:[{file_name:'sample.srt',fid:'9',size:3}]}),
    createTasksFromDownloadData:async(_,sink)=>sink('sample.srt').write('sub'),
    setListener(l){this.done=l.onSuccess},start(){this.done({fileName:'sample.srt'})}
   }));
   require('fs').writeFileSync('counts.json',JSON.stringify(counts));process.exit(0)
  })().catch(e=>{console.error(e);process.exit(1)});
  `;
 }
 return compile.call(this,src,name)
}
