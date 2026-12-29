export default async function handler(req,res){
 const url=req.query.url||'';
 if(!/^https:\/\/(www\.|m\.)?facebook\.com\/share\//.test(url)) return res.status(400).json({error:'bad'});
 try{
  const r=await fetch(url,{redirect:'follow',headers:{'User-Agent':'Mozilla/5.0 (Linux; Android 13) [FBAN/FB4A;FBAV/450.0.0.0.0;]'}});
  return res.json({final:r.url});
 }catch(e){return res.status(502).json({error:String(e)})}
}
