const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });

renderer.setSize(window.innerWidth, window.innerHeight);
renderer.setClearColor(0x000000, 1);
document.getElementById('canvas-container').appendChild(renderer.domElement);

camera.position.z = 30;

// Lighting
const ambientLight = new THREE.AmbientLight(0xffffff, 0.5);
scene.add(ambientLight);

const pointLight1 = new THREE.PointLight(0x00ffff, 1, 100);
pointLight1.position.set(20, 20, 20);
scene.add(pointLight1);

const pointLight2 = new THREE.PointLight(0xff00ff, 0.8, 100);
pointLight2.position.set(-20, -20, 20);
scene.add(pointLight2);

// Create geometric objects
const objects = [];

// Cube
const cubeGeometry = new THREE.BoxGeometry(5, 5, 5);
const cubeMaterial = new THREE.MeshPhongMaterial({ color: 0x00ffff });
const cube = new THREE.Mesh(cubeGeometry, cubeMaterial);
cube.position.x = -15;
scene.add(cube);
objects.push({ mesh: cube, rotation: [0.01, 0.005, 0.008] });

// Sphere
const sphereGeometry = new THREE.SphereGeometry(4, 32, 32);
const sphereMaterial = new THREE.MeshPhongMaterial({ color: 0xff00ff });
const sphere = new THREE.Mesh(sphereGeometry, sphereMaterial);
sphere.position.x = 0;
scene.add(sphere);
objects.push({ mesh: sphere, rotation: [0.008, 0.01, 0.006] });

// Icosahedron
const icoGeometry = new THREE.IcosahedronGeometry(4, 4);
const icoMaterial = new THREE.MeshPhongMaterial({ color: 0x00ff00 });
const icosahedron = new THREE.Mesh(icoGeometry, icoMaterial);
icosahedron.position.x = 15;
scene.add(icosahedron);
objects.push({ mesh: icosahedron, rotation: [0.012, 0.007, 0.01] });

// Torus
const torusGeometry = new THREE.TorusGeometry(5, 1.5, 16, 100);
const torusMaterial = new THREE.MeshPhongMaterial({ color: 0xffff00 });
const torus = new THREE.Mesh(torusGeometry, torusMaterial);
torus.position.y = -15;
torus.rotation.x = 0.5;
scene.add(torus);
objects.push({ mesh: torus, rotation: [0.006, 0.01, 0.005] });

// Particle system
const particleGeometry = new THREE.BufferGeometry();
const particleCount = 1000;
const positionArray = new Float32Array(particleCount * 3);

for (let i = 0; i < particleCount * 3; i++) {
    positionArray[i] = (Math.random() - 0.5) * 100;
}

particleGeometry.setAttribute('position', new THREE.BufferAttribute(positionArray, 3));

const particleMaterial = new THREE.PointsMaterial({
    size: 0.2,
    color: 0x00ffff,
    transparent: true,
    opacity: 0.6
});

const particles = new THREE.Points(particleGeometry, particleMaterial);
scene.add(particles);

// Mouse interaction
let mouseX = 0;
let mouseY = 0;

document.addEventListener('mousemove', (e) => {
    mouseX = (e.clientX / window.innerWidth) * 2 - 1;
    mouseY = -(e.clientY / window.innerHeight) * 2 + 1;
});

// Animation loop
function animate() {
    requestAnimationFrame(animate);

    // Rotate objects
    objects.forEach((obj) => {
        obj.mesh.rotation.x += obj.rotation[0];
        obj.mesh.rotation.y += obj.rotation[1];
        obj.mesh.rotation.z += obj.rotation[2];
    });

    // Rotate particles
    particles.rotation.x += 0.0001;
    particles.rotation.y += 0.0001;

    // Update lights
    pointLight1.position.x = Math.cos(Date.now() * 0.001) * 25;
    pointLight1.position.z = Math.sin(Date.now() * 0.001) * 25;

    pointLight2.position.x = Math.cos(Date.now() * 0.0008 + Math.PI) * 25;
    pointLight2.position.z = Math.sin(Date.now() * 0.0008 + Math.PI) * 25;

    // Camera follow mouse
    camera.position.x += (mouseX * 5 - camera.position.x) * 0.05;
    camera.position.y += (mouseY * 5 - camera.position.y) * 0.05;
    camera.lookAt(scene.position);

    renderer.render(scene, camera);
}

// Handle window resize
window.addEventListener('resize', () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
});

animate();
