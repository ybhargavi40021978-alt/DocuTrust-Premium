// Hero 3D Scene

let scene, camera, renderer, particleSystem;

function initHeroScene() {
    const container = document.getElementById('hero-3d-container');
    if (!container) return;

    // Scene setup
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0xf0f4ff);

    // Camera
    camera = new THREE.PerspectiveCamera(60, container.clientWidth / container.clientHeight, 0.1, 100);
    camera.position.set(0, 0, 8);
    camera.lookAt(0, 0, 0);

    // Renderer
    renderer = new THREE.WebGLRenderer({ 
        antialias: true, 
        alpha: true 
    });
    renderer.setSize(container.clientWidth, container.clientHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    container.appendChild(renderer.domElement);

    // Lights
    const ambientLight = new THREE.AmbientLight(0x404040);
    scene.add(ambientLight);

    const directionalLight = new THREE.DirectionalLight(0x0066ff, 0.5);
    directionalLight.position.set(5, 5, 5);
    scene.add(directionalLight);

    const directionalLight2 = new THREE.DirectionalLight(0x7c3aed, 0.3);
    directionalLight2.position.set(-5, -3, 5);
    scene.add(directionalLight2);

    // Main object - floating document with glowing effects
    createDocumentObject();

    // Particles
    particleSystem = new ParticleSystem(scene);

    // Handle resize
    window.addEventListener('resize', () => {
        if (container) {
            const width = container.clientWidth;
            const height = container.clientHeight;
            renderer.setSize(width, height);
            camera.aspect = width / height;
            camera.updateProjectionMatrix();
        }
    });

    animate();
}

function createDocumentObject() {
    // Create a group for the document
    const group = new THREE.Group();

    // Main document shape
    const geometry = new THREE.BoxGeometry(2.5, 3.2, 0.1);
    const material = new THREE.MeshPhysicalMaterial({
        color: 0xffffff,
        metalness: 0.1,
        roughness: 0.4,
        clearcoat: 0.8,
        clearcoatRoughness: 0.2,
        transparent: true,
        opacity: 0.95
    });
    const document = new THREE.Mesh(geometry, material);
    group.add(document);

    // Document lines (text simulation)
    const lineMaterial = new THREE.MeshBasicMaterial({ color: 0x0066ff, transparent: true, opacity: 0.3 });
    for (let i = 0; i < 8; i++) {
        const lineGeo = new THREE.BoxGeometry(1.8, 0.03, 0.02);
        const line = new THREE.Mesh(lineGeo, lineMaterial);
        line.position.set(0, 1.2 - i * 0.35, 0.06);
        group.add(line);
    }

    // Floating animation
    group.position.y = 0.5;
    group.userData = {
        floating: true,
        rotSpeed: 0.005
    };

    scene.add(group);

    // Add glowing ring
    const ringGeo = new THREE.RingGeometry(1.6, 2.0, 64);
    const ringMat = new THREE.MeshBasicMaterial({
        color: 0x0066ff,
        transparent: true,
        opacity: 0.15,
        side: THREE.DoubleSide
    });
    const ring = new THREE.Mesh(ringGeo, ringMat);
    ring.rotation.x = -Math.PI / 2;
    ring.position.y = -1.8;
    scene.add(ring);

    // Add floating particles around document
    const particleCount = 50;
    const particleGeo = new THREE.BufferGeometry();
    const particlePos = new Float32Array(particleCount * 3);
    for (let i = 0; i < particleCount * 3; i++) {
        particlePos[i] = (Math.random() - 0.5) * 6;
    }
    particleGeo.setAttribute('position', new THREE.BufferAttribute(particlePos, 3));
    const particleMat = new THREE.PointsMaterial({
        color: 0x0066ff,
        size: 0.03,
        transparent: true,
        opacity: 0.4,
        blending: THREE.AdditiveBlending
    });
    const particles = new THREE.Points(particleGeo, particleMat);
    particles.position.y = 0.5;
    scene.add(particles);

    // Store references for animation
    scene.userData.documentGroup = group;
    scene.userData.ring = ring;
    scene.userData.particles = particles;
}

function animate() {
    requestAnimationFrame(animate);

    // Animate document
    const group = scene.userData.documentGroup;
    if (group) {
        group.rotation.y += 0.005;
        group.position.y = 0.5 + Math.sin(Date.now() * 0.001) * 0.15;
    }

    // Animate ring
    const ring = scene.userData.ring;
    if (ring) {
        ring.rotation.z += 0.005;
        ring.scale.x = 1 + Math.sin(Date.now() * 0.0008) * 0.05;
        ring.scale.y = 1 + Math.cos(Date.now() * 0.0008) * 0.05;
    }

    // Animate particles
    const particles = scene.userData.particles;
    if (particles) {
        particles.rotation.y += 0.001;
        particles.rotation.x += 0.0005;
    }

    // Animate particle system
    if (particleSystem) {
        particleSystem.animate();
    }

    if (renderer && scene && camera) {
        renderer.render(scene, camera);
    }
}

// Initialize when DOM is ready
if (document.getElementById('hero-3d-container')) {
    // Wait for Three.js to load
    if (typeof THREE !== 'undefined') {
        initHeroScene();
    } else {
        document.addEventListener('load', () => {
            if (typeof THREE !== 'undefined') {
                initHeroScene();
            }
        });
    }
}