import * as T from 'three';
export function aircraft(canvas){
 const r=new T.WebGLRenderer({canvas,alpha:true,antialias:true});r.setSize(1080,1920);const s=new T.Scene(),c=new T.PerspectiveCamera(40,1080/1920,.1,200);
 const p=new T.Group();s.add(p);const mat=new T.MeshStandardMaterial({color:0x646b53,metalness:.65,roughness:.45});
 function part(g,x,y,z){const m=new T.Mesh(g,mat);m.position.set(x,y,z);p.add(m);return m}
 part(new T.SphereGeometry(1,32,16),0,0,0).scale.set(.48,.5,2.8);
 part(new T.BoxGeometry(7,.12,1.45),0,0,0);
 part(new T.BoxGeometry(2.5,.12,.7),0,0,2.1);
 part(new T.BoxGeometry(.12,1,.8),0,.5,2.1);
 const props=[];for(const x of [-1.7,1.7]){part(new T.CylinderGeometry(.38,.38,1.6,24),x,0,-.3).rotation.x=Math.PI/2;const q=new T.Group();q.position.set(x,0,-1.2);p.add(q);for(let i=0;i<3;i++){const b=new T.Mesh(new T.BoxGeometry(.09,1.5,.05),mat);b.rotation.z=i*Math.PI/3;q.add(b)}props.push(q)}
 s.add(new T.HemisphereLight(0xe5edff,0x51463a,2));const l=new T.DirectionalLight(0xffddb1,3);l.position.set(5,8,-4);s.add(l);
 return t=>{p.rotation.z=.12*Math.sin(t*.8);p.position.y=.2*Math.sin(t);p.position.z=-t*.18;props.forEach(q=>q.rotation.z=t*48);c.position.set(7,3,-10-t*.12);c.lookAt(p.position);r.render(s,c)}
}