// Black satin, lit like a product photo. One height field, three soft lights.
// Every phase is a whole multiple of `a`, so a full turn of `a` loops without a seam.
export const VERT = `#version 300 es
in vec2 p; out vec2 uv; void main(){ uv = p*.5+.5; gl_Position = vec4(p,0.,1.); }`;

export const SILK = `#version 300 es
precision highp float;
in vec2 uv; out vec4 o;
uniform vec2 res; uniform float a, dim, hue, fold, shade;

float field(vec2 p){
  vec2 q = p;
  q += .55*vec2(sin(.9*q.y + a), cos(.8*q.x - a + .4));
  q += .30*vec2(sin(1.7*q.y - a + 1.7), cos(1.9*q.x + a + .6));
  q += .10*vec2(sin(3.6*q.y + 2.*a), cos(3.3*q.x - a + 2.));
  float w = fold*(1.5*q.x + 1.0*q.y) + .7*sin(1.2*q.y + a);
  return sin(w) + .22*sin(2.1*w + 1.3*q.y - a);
}
float H(vec2 u){
  vec2 p = (u - .5)*vec2(res.x/res.y, 1.)*2.5;
  return field(p);
}
vec3 film(float t){ return .5 + .5*cos(6.2831*(t + vec3(.0,.10,.22))); }

void main(){
  vec2 e = vec2(1.4/res.y*1.6, 0.);
  vec2 ex = vec2(e.x*res.y/res.x, 0.), ey = vec2(0., e.x);
  float h = H(uv);
  vec2 g = vec2(H(uv+ex)-H(uv-ex), H(uv+ey)-H(uv-ey))/(2.*e.x)*.5;
  vec3 n = normalize(vec3(-g*.80, 1.));
  vec3 v = vec3(0.,0.,1.);
  vec3 key  = normalize(vec3(-.55, .72, .62));
  vec3 fill = normalize(vec3(.82, -.18, .42));
  vec3 hk = normalize(key+v), hf = normalize(fill+v);
  float s1 = pow(max(dot(n,hk),0.), 34.);
  float s2 = pow(max(dot(n,hf),0.), 18.);
  float body = max(dot(n,key),0.);
  float fres = pow(1.-n.z, 2.2);
  vec3 pearl = vec3(.93,.93,.96);
  vec3 ir = mix(vec3(.70,.75,.95), film(hue + fres*.6 + h*.08), .5);
  vec3 c = vec3(.016,.018,.024);
  c += vec3(.050,.054,.070)*body;
  c += pearl*(s1*.95 + pow(s1,6.)*.55);
  c += ir*(s2*.52 + pow(s2,5.)*.35);
  c += ir*fres*.46*(.35+.65*body);
  c *= mix(1., smoothstep(-.15, .95, uv.x*.75 + uv.y*.45), shade);
  c *= dim;
  c = c/(1.+c*.32);
  c = pow(c, vec3(.86));
  float gr = fract(sin(dot(gl_FragCoord.xy, vec2(12.9898,78.233)))*43758.5453);
  o = vec4(c + (gr-.5)/190., 1.);
}`;

export function program(gl, frag, vert = VERT, attrs = ["p"]){
  const s = (type, src) => { const x = gl.createShader(type); gl.shaderSource(x, src); gl.compileShader(x);
    if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
  const p = gl.createProgram();
  gl.attachShader(p, s(gl.VERTEX_SHADER, vert)); gl.attachShader(p, s(gl.FRAGMENT_SHADER, frag));
  attrs.forEach((a, i) => gl.bindAttribLocation(p, i, a)); gl.linkProgram(p);
  if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
  const u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
  for (let i = 0; i < n; i++){ const a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); }
  return { p, u };
}
export function quad(gl){
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1,3,-1,-1,3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
}
