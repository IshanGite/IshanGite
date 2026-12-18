// The loan marks as a landscape. Left to right is price per 100 owed, front to back is time,
// and height is the share of that quarter's loans at that price (compressed, so the small numbers show).
import { program } from "./silk.js";

const VERT = `#version 300 es
in vec3 p; in vec3 n; in vec2 g; uniform mat4 m; out vec3 N, P; out vec2 G;
void main(){ N = n; P = p; G = g; gl_Position = m*vec4(p,1.); }`;
const FRAG = `#version 300 es
precision highp float;
in vec3 N, P; in vec2 G; out vec4 o; uniform vec3 eye;
void main(){
  vec3 n = normalize(N), v = normalize(eye-P);
  vec3 k = normalize(vec3(-.5,.75,.35)), f = normalize(vec3(.9,.25,-.4));
  float s = pow(max(dot(n,normalize(k+v)),0.),30.), r = pow(max(dot(n,normalize(f+v)),0.),14.);
  vec3 ice = vec3(.50,.64,.92);
  float h = clamp(P.y/.85,0.,1.);
  vec3 c = vec3(.016,.018,.025) + mix(vec3(.05,.056,.075), vec3(.20,.25,.38), h)*max(dot(n,k),0.);
  c += vec3(.93)*s*(.30+.7*h) + ice*r*.6 + ice*pow(1.-max(dot(n,v),0.),3.)*.22;
  vec2 d = abs(fract(G-.5)-.5)/fwidth(G);
  float line = 1.-smoothstep(.6,1.7,d.y), across = 1.-smoothstep(.4,1.3,d.x);
  c += mix(vec3(.17,.19,.25), vec3(1.1,1.15,1.25), h)*line*(.55+.45*h) + vec3(.07,.08,.10)*across;
  c = pow(c/(1.+c*.25), vec3(.86));
  o = vec4(c,1.);
}`;

const mul = (a, b) => { const o = new Float32Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) for (let k = 0; k < 4; k++) o[j * 4 + i] += a[k * 4 + i] * b[j * 4 + k]; return o; };
const sub = (a, b) => a.map((v, i) => v - b[i]), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const unit = a => { const l = Math.hypot(...a) || 1; return a.map(v => v / l); }, dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
function look(eye, at) {
  const z = unit(sub(eye, at)), x = unit(cross([0, 1, 0], z)), y = cross(z, x);
  return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, eye), -dot(y, eye), -dot(z, eye), 1]);
}
const lens = (f, asp, n, r) => new Float32Array([f / asp, 0, 0, 0, 0, f, 0, 0, 0, 0, (r + n) / (n - r), -1, 0, 0, 2 * r * n / (n - r), 0]);
// Monotone-ish cubic, clamped so the surface never dips below zero.
const cubic = (p, t) => Math.max(0, p[1] + .5 * t * (p[2] - p[0] + t * (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3] + t * (3 * (p[1] - p[2]) + p[3] - p[0]))));
const at = (a, t) => { const i = Math.floor(t), q = k => a[Math.min(a.length - 1, Math.max(0, k))]; return cubic([q(i - 1), q(i), q(i + 1), q(i + 2)], t - i); };

export async function terrain(gl, w, h) {
  const { rows, bucket_from: lo, bucket_width: bw } = await (await fetch("../data/marks.json")).json();
  const H = rows.map(r => [...r.counts, 0].map(c => Math.pow(c / r.loans, .45) * 1.02));
  const nq = H.length, nb = H[0].length, U = (nb - 1) * 8, V = (nq - 1) * 12;
  const X = u => (u / (nb - 1) - .5) * 3.3, Z = v => (.5 - v / (nq - 1)) * 2.3;
  const grid = Array.from({ length: V + 1 }, (_, j) => { const cols = Array.from({ length: nb }, (_, i) => at(H.map(r => r[i]), j / 12)); return Array.from({ length: U + 1 }, (_, i) => at(cols, i / 8)); });
  const data = [], idx = [];
  for (let j = 0; j <= V; j++) for (let i = 0; i <= U; i++) {
    const y = (a, b) => grid[Math.min(V, Math.max(0, b))][Math.min(U, Math.max(0, a))];
    const sx = X(1 / 8) - X(0), sz = Z(1 / 12) - Z(0);
    data.push(X(i / 8), y(i, j), Z(j / 12), ...unit([-(y(i + 1, j) - y(i - 1, j)) / (2 * sx), 1, -(y(i, j + 1) - y(i, j - 1)) / (2 * sz)]), i / 8, j / 12);
    if (i < U && j < V) { const k = j * (U + 1) + i; idx.push(k, k + 1, k + U + 2, k, k + U + 2, k + U + 1); }
  }
  const s = program(gl, FRAG, VERT, ["p", "n", "g"]); gl.useProgram(s.p);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(data), gl.STATIC_DRAW);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(idx), gl.STATIC_DRAW);
  [3, 3, 2].forEach((n, k) => { gl.enableVertexAttribArray(k); gl.vertexAttribPointer(k, n, gl.FLOAT, false, 32, [0, 12, 24][k]); });
  gl.enable(gl.DEPTH_TEST); gl.viewport(0, 0, w, h); gl.clearColor(.039, .043, .059, 1);
  return a => {
    const yaw = -.62 + .26 * Math.sin(a), pitch = .46 + .05 * Math.cos(a), R = 4.6, c = [-.13, .16, 0];
    const eye = [c[0] + R * Math.cos(pitch) * Math.sin(yaw), c[1] + R * Math.sin(pitch), c[2] + R * Math.cos(pitch) * Math.cos(yaw)];
    const m = mul(lens(2.62, w / h, .1, 30), look(eye, c));
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniformMatrix4fv(s.u.m, false, m); gl.uniform3fv(s.u.eye, eye);
    gl.drawElements(gl.TRIANGLES, idx.length, gl.UNSIGNED_INT, 0);
    const put = (t, p, al) => { const q = [0, 1, 3].map(i => m[i] * p[0] + m[4 + i] * p[1] + m[8 + i] * p[2] + m[12 + i]); return { t, x: (q[0] / q[2] + 1) * w / 2, y: (1 - q[1] / q[2]) * h / 2, s: 30, f: "#9a9faa", a: al }; };
    const price = v => X((v - lo) / bw - .5);
    return [...[60, 70, 80, 90, 100].map(v => put(String(v), [price(v), 0, Z(0) + .17], "center")),
      ...rows.flatMap((r, j) => r.quarter.endsWith("12-31") ? [put("Dec " + r.quarter.slice(0, 4), [X(0) - .07, 0, Z(j)], "right")] : [])];
  };
}
