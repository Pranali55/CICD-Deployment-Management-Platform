const $=id=>document.getElementById(id);
async function api(path,options={}){const r=await fetch("/api"+path,{...options,headers:{"Content-Type":"application/json",...(options.headers||{})}});const data=r.status===204?null:await r.json();if(!r.ok)throw new Error(data.detail||"API request failed");return data;}
function el(tag,text,className){const n=document.createElement(tag);n.textContent=text??"";if(className)n.className=className;return n;}
let projectCache=[];
async function load(){
 try{
  const [summary,projects]=await Promise.all([api("/dashboard/summary"),api("/projects")]);
  $("projects-count").textContent=summary.total_projects;$("deployments-count").textContent=summary.total_deployments;
  $("success-count").textContent=summary.successful_deployments;$("failed-count").textContent=summary.failed_deployments;
  projectCache=projects;renderProjects(projects);await loadRuns(projects);
 }catch(e){alert(e.message);}
}
function renderProjects(projects){
 const host=$("project-list");host.innerHTML="";
 if(!projects.length){host.append(el("p","No projects registered yet.","muted"));return;}
 projects.forEach(p=>{
  const card=el("div","","project-card");const top=el("div","","project-top");top.append(el("strong",p.name));top.append(el("span",p.environment,"status queued"));
  card.append(top,el("p",p.repository_url),el("div",`Branch: ${p.default_branch}`,"project-meta"));
  const actions=el("div","","project-actions");const run=el("button","Run demo pipeline");run.onclick=()=>trigger(p);const history=el("button","View runs","secondary");history.onclick=()=>loadRuns([p]);actions.append(run,history);card.append(actions);host.append(card);
 });
}
async function trigger(project){
 const branch=prompt("Branch to deploy:",project.default_branch);if(branch===null)return;
 const environment=prompt("Target environment (development, staging, production):",project.environment);if(environment===null)return;
 try{await api(`/projects/${project.id}/deployments`,{method:"POST",body:JSON.stringify({branch,environment,commit_sha:"local-demo",triggered_by:"dashboard"})});await load();}
 catch(e){alert(e.message);}
}
async function loadRuns(projects){
 const rows=$("run-rows");rows.innerHTML="";let all=[];
 for(const p of projects){try{const runs=await api(`/projects/${p.id}/runs`);runs.forEach(r=>all.push({...r,project_name:p.name}));}catch(e){console.error(e);}}
 all.sort((a,b)=>new Date(b.started_at)-new Date(a.started_at));
 if(!all.length){const tr=el("tr","");const td=el("td","No deployments yet.");td.colSpan=6;tr.append(td);rows.append(tr);return;}
 all.slice(0,30).forEach(run=>{
  const tr=el("tr","");const values=[`#${run.id}`,run.project_name,run.branch,run.environment];
  values.forEach(v=>tr.append(el("td",v)));
  const status=el("td","");status.append(el("span",run.status,"status "+run.status));tr.append(status);
  const cell=el("td","");const btn=el("button","View logs","small-btn");btn.onclick=()=>viewLogs(run.id);cell.append(btn);tr.append(cell);rows.append(tr);
 });
}
async function viewLogs(id){
 try{const logs=await api(`/deployments/${id}/logs`);$("log-content").textContent=logs.map(l=>`[${new Date(l.created_at).toLocaleTimeString()}] ${l.level} ${l.message}`).join("\n")||"No logs available.";$("log-modal").classList.remove("hidden");}
 catch(e){alert(e.message);}
}
$("project-form").addEventListener("submit",async e=>{
 e.preventDefault();const data=Object.fromEntries(new FormData(e.target).entries());if(!data.description)data.description=null;
 try{await api("/projects",{method:"POST",body:JSON.stringify(data)});$("project-message").textContent="Project registered.";e.target.reset();e.target.elements.default_branch.value="main";await load();}
 catch(err){$("project-message").textContent=err.message;}
});
$("reload").onclick=load;$("close-modal").onclick=()=>$("log-modal").classList.add("hidden");
$("log-modal").onclick=e=>{if(e.target.id==="log-modal")$("log-modal").classList.add("hidden");};
load();
