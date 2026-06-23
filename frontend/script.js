// Main page JavaScript

document.addEventListener('DOMContentLoaded', () => {
    console.log('🚀 DocuTrust-Premium main page loaded');
    
    // ============== SMOOTH SCROLL FOR ANCHOR LINKS ==============
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            if (targetId && targetId !== '#') {
                const target = document.querySelector(targetId);
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            }
        });
    });

    // ============== NAVBAR SCROLL EFFECT ==============
    const navbar = document.querySelector('.navbar');
    let lastScroll = 0;

    window.addEventListener('scroll', () => {
        const currentScroll = window.pageYOffset;
        if (currentScroll > 100) {
            navbar.style.boxShadow = '0 4px 20px rgba(0,0,0,0.1)';
            navbar.style.background = 'rgba(255,255,255,0.95)';
        } else {
            navbar.style.boxShadow = 'none';
            navbar.style.background = 'rgba(255,255,255,0.9)';
        }
        lastScroll = currentScroll;
    });

    // ============== "GET STARTED FREE" BUTTON ==============
    const getStartedBtn = document.querySelector('.btn-primary.btn-large');
    if (getStartedBtn) {
        getStartedBtn.addEventListener('click', function(e) {
            e.preventDefault();
            window.location.href = 'workspace.html';
        });
    }

    // ============== "LAUNCH APP" BUTTON ==============
    const launchAppBtn = document.querySelector('.nav-actions .btn-primary');
    if (launchAppBtn) {
        launchAppBtn.addEventListener('click', function(e) {
            e.preventDefault();
            window.location.href = 'workspace.html';
        });
    }

    // ============== "WATCH DEMO" BUTTON ==============
    const watchDemoBtn = document.getElementById('watch-demo-btn');
    if (watchDemoBtn) {
        watchDemoBtn.addEventListener('click', function(e) {
            e.preventDefault();
            showDemoModal();
        });
    }

    // ============== MODAL CLOSE ==============
    const modalCloseBtn = document.getElementById('modal-close-btn');
    if (modalCloseBtn) {
        modalCloseBtn.addEventListener('click', function() {
            closeDemoModal();
        });
    }

    // ============== START EXPLORING BUTTON ==============
    const startExploringBtn = document.getElementById('start-exploring-btn');
    if (startExploringBtn) {
        startExploringBtn.addEventListener('click', function(e) {
            e.preventDefault();
            closeDemoModal();
            window.location.href = 'workspace.html';
        });
    }

    // ============== FEATURE CARD HOVER EFFECT ==============
    document.querySelectorAll('.feature-card').forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-8px)';
            this.style.boxShadow = '0 12px 40px rgba(0,0,0,0.1)';
        });
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = 'none';
        });
    });

    // ============== FEATURE "LEARN MORE" BUTTONS ==============
    document.querySelectorAll('.feature-link').forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const card = this.closest('.feature-card');
            if (card) {
                const icon = card.querySelector('.feature-icon')?.textContent || '📄';
                const title = card.querySelector('h3')?.textContent || 'Feature';
                const description = card.querySelector('p')?.textContent || 'Learn more about this feature.';
                showFeatureDetails(icon, title, description);
            }
        });
    });

    // ============== SCROLL REVEAL ANIMATIONS ==============
    const revealElements = document.querySelectorAll('.feature-card, .pricing-card');
    
    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, { threshold: 0.1 });

    revealElements.forEach(el => {
        revealObserver.observe(el);
    });

    // ============== HERO STATS ANIMATION - COUNTER ==============
    const statNumbers = document.querySelectorAll('.stat-number');
    const statObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const el = entry.target;
                const text = el.textContent;
                const num = parseFloat(text);
                if (!isNaN(num)) {
                    animateNumber(el, num);
                }
                statObserver.unobserve(el);
            }
        });
    }, { threshold: 0.5 });

    statNumbers.forEach(stat => statObserver.observe(stat));

    // ============== NAVIGATION LINKS ==============
    document.querySelectorAll('.nav-links a').forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            
            if (href && href.startsWith('#')) {
                e.preventDefault();
                const targetId = href;
                const target = document.querySelector(targetId);
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
                // Close mobile menu if open
                const navLinks = document.querySelector('.nav-links');
                if (navLinks) {
                    navLinks.classList.remove('active');
                }
            }
        });
    });

    // ============== MOBILE MENU TOGGLE ==============
    const navToggle = document.querySelector('.nav-toggle');
    if (navToggle) {
        navToggle.addEventListener('click', function() {
            const navLinks = document.querySelector('.nav-links');
            if (navLinks) {
                navLinks.classList.toggle('active');
            }
        });
    }

    // ============== KEYBOARD SHORTCUTS ==============
    document.addEventListener('keydown', function(e) {
        if (e.key === 'g' && !e.ctrlKey && !e.metaKey) {
            if (!e.target.closest('input, textarea, button, a')) {
                window.location.href = 'workspace.html';
            }
        }
        if (e.key === 'Escape') {
            const demoModal = document.getElementById('demo-modal');
            if (demoModal && demoModal.classList.contains('active')) {
                closeDemoModal();
            }
            const featureModal = document.getElementById('feature-modal');
            if (featureModal && featureModal.classList.contains('active')) {
                closeFeatureModal();
            }
        }
    });

    // ============== PRICING BUTTONS ==============
    document.querySelectorAll('.pricing-btn').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const text = this.textContent.trim();
            if (text.includes('Contact Sales')) {
                showContactSales();
            } else if (text.includes('Start Free Trial')) {
                window.location.href = 'workspace.html';
            } else if (text.includes('Get Started')) {
                window.location.href = 'workspace.html';
            } else {
                window.location.href = 'workspace.html';
            }
        });
    });

    // ============== FOOTER LINKS ==============
    document.querySelectorAll('.footer-column a, .footer-legal a').forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href && href.startsWith('#')) {
                e.preventDefault();
                const target = document.querySelector(href);
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            }
        });
    });

    // ============== SOCIAL MEDIA LINKS ==============
    document.querySelectorAll('.footer-socials a').forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const platform = this.querySelector('i')?.className || 'social';
            alert(`🌐 You clicked on ${platform.replace('fab fa-', '').toUpperCase()}\n\nThis would open the ${platform.replace('fab fa-', '').toUpperCase()} page in production.`);
        });
    });

    // ============== FLOATING ELEMENTS ANIMATION ==============
    document.querySelectorAll('.floating-element').forEach((el, index) => {
        el.style.animationDelay = `${index * 0.3}s`;
    });
});

// ============== FEATURE DETAILS MODAL ==============
function showFeatureDetails(icon, title, description) {
    // Feature details data
    const featureData = {
        'Multi-Format Support': {
            details: 'DocuTrust-Premium supports a wide range of document formats including:\n\n• PDF (.pdf)\n• Microsoft Word (.docx)\n• Text files (.txt, .md)\n• Excel spreadsheets (.csv, .xlsx)\n• PowerPoint presentations (.pptx)\n• HTML (.html)\n• JSON (.json)\n• XML (.xml)\n\nThis ensures you can analyze any document type in your workflow.',
            benefits: '✅ Seamless integration with your existing documents\n✅ No need to convert files\n✅ Consistent analysis across all formats',
            useCase: 'Ideal for: Legal teams, researchers, content creators, and businesses managing diverse document types.'
        },
        'Advanced RAG Pipeline': {
            details: 'Our RAG (Retrieval-Augmented Generation) pipeline includes:\n\n• Intelligent document chunking\n• Semantic search with vector embeddings\n• Multi-stage retrieval with relevance grading\n• Hallucination detection\n• Answer verification\n• Query rewriting for better results\n\nThis ensures accurate, reliable answers from your documents.',
            benefits: '✅ State-of-the-art AI technology\n✅ High accuracy with hallucination detection\n✅ Transparent source citations\n✅ Continuous improvement',
            useCase: 'Ideal for: Knowledge workers, analysts, researchers, and anyone needing accurate document insights.'
        },
        'Real-Time Processing': {
            details: 'Get instant responses with:\n\n• Real-time document processing\n• Live progress tracking\n• WebSocket-based updates\n• Instant query responses\n• Background processing for large documents\n\nNo more waiting for batch processing.',
            benefits: '✅ Immediate results\n✅ Transparent progress tracking\n✅ Efficient workflow\n✅ Quick iteration',
            useCase: 'Ideal for: Time-sensitive projects, customer support, live demonstrations, and interactive analysis.'
        },
        'Enterprise Security': {
            details: 'Enterprise-grade security features:\n\n• End-to-end encryption\n• Secure document storage\n• Role-based access control\n• Audit logging\n• Compliance with GDPR, HIPAA\n• Data privacy protection\n\nYour documents remain secure and private.',
            benefits: '✅ Peace of mind\n✅ Regulatory compliance\n✅ Data protection\n✅ Trusted by enterprises',
            useCase: 'Ideal for: Healthcare, finance, legal, government, and any organization handling sensitive data.'
        },
        'Precise Answers': {
            details: 'Get precise, accurate answers through:\n\n• Advanced query rewriting\n• Multi-stage retrieval\n• Relevance scoring\n• Context-aware generation\n• Source verification\n• Confidence scoring\n\nEvery answer comes with citations and confidence metrics.',
            benefits: '✅ High accuracy\n✅ Verified answers\n✅ Source transparency\n✅ Reduced hallucinations',
            useCase: 'Ideal for: Research, fact-checking, knowledge management, and critical decision-making.'
        },
        'Analytics Dashboard': {
            details: 'Comprehensive analytics including:\n\n• Document processing metrics\n• Query performance tracking\n• Confidence scores\n• Usage statistics\n• Activity timelines\n• Document type distribution\n• Response time analysis\n\nMake data-driven decisions with clear insights.',
            benefits: '✅ Track performance\n✅ Identify trends\n✅ Measure ROI\n✅ Optimize workflows',
            useCase: 'Ideal for: Team leads, managers, administrators, and data-driven organizations.'
        }
    };

    // Get feature data or use default
    const data = featureData[title] || {
        details: 'This feature provides powerful capabilities to enhance your document analysis workflow.',
        benefits: '✅ Enhanced productivity\n✅ Better insights\n✅ Improved accuracy',
        useCase: 'Ideal for professionals and businesses seeking advanced document analysis.'
    };

    // Create modal if it doesn't exist
    let modal = document.getElementById('feature-modal');
    
    if (!modal) {
        modal = document.createElement('div');
        modal.id = 'feature-modal';
        modal.className = 'modal';
        modal.innerHTML = `
            <div class="modal-content glass-modal feature-modal-content">
                <div class="modal-header">
                    <h2><span id="feature-modal-icon">📄</span> <span id="feature-modal-title">Feature Details</span></h2>
                    <button class="modal-close" onclick="closeFeatureModal()">&times;</button>
                </div>
                <div class="modal-body">
                    <div class="feature-details">
                        <div class="feature-detail-section">
                            <h4><i class="fas fa-info-circle"></i> Overview</h4>
                            <p id="feature-modal-details"></p>
                        </div>
                        <div class="feature-detail-section">
                            <h4><i class="fas fa-check-circle"></i> Benefits</h4>
                            <ul id="feature-modal-benefits"></ul>
                        </div>
                        <div class="feature-detail-section">
                            <h4><i class="fas fa-users"></i> Best For</h4>
                            <p id="feature-modal-use-case"></p>
                        </div>
                        <div class="feature-modal-actions">
                            <button class="btn-primary" onclick="closeFeatureModal(); window.location.href='workspace.html'">
                                <i class="fas fa-rocket"></i> Try It Now
                            </button>
                            <button class="btn-secondary" onclick="closeFeatureModal()">
                                <i class="fas fa-times"></i> Close
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        `;
        document.body.appendChild(modal);
    }

    // Update modal content
    document.getElementById('feature-modal-icon').textContent = icon;
    document.getElementById('feature-modal-title').textContent = title;
    document.getElementById('feature-modal-details').textContent = data.details;

    // Benefits list
    const benefitsList = document.getElementById('feature-modal-benefits');
    benefitsList.innerHTML = '';
    const benefits = data.benefits.split('\n').filter(b => b.trim());
    benefits.forEach(benefit => {
        const li = document.createElement('li');
        li.innerHTML = benefit;
        benefitsList.appendChild(li);
    });

    document.getElementById('feature-modal-use-case').textContent = data.useCase;

    // Show modal
    modal.classList.add('active');
    modal.style.display = 'flex';
    document.body.style.overflow = 'hidden';
}

function closeFeatureModal() {
    const modal = document.getElementById('feature-modal');
    if (modal) {
        modal.classList.remove('active');
        modal.style.display = 'none';
        document.body.style.overflow = '';
    }
}

// ============== ANIMATE NUMBER ==============
function animateNumber(element, target) {
    let current = 0;
    const duration = 1500;
    const steps = 60;
    const increment = target / steps;
    const stepTime = duration / steps;

    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            current = target;
            clearInterval(timer);
        }
        if (Number.isInteger(target)) {
            element.textContent = Math.floor(current);
        } else {
            const value = current.toFixed(1);
            element.textContent = value + '%';
        }
    }, stepTime);
}

// ============== CONTACT SALES ==============
function showContactSales() {
    alert('📞 Please contact our sales team:\n\n📧 Email: sales@docutrust.com\n📱 Phone: +1 (800) 555-0199\n\nOur team will get back to you within 24 hours.');
}

// ============== TOGGLE MOBILE MENU ==============
function toggleMobileMenu() {
    const navLinks = document.querySelector('.nav-links');
    if (navLinks) {
        navLinks.classList.toggle('active');
    }
}

// ============== DEMO MODAL FUNCTIONS ==============
function showDemoModal() {
    let modal = document.getElementById('demo-modal');
    
    if (!modal) {
        modal = document.createElement('div');
        modal.id = 'demo-modal';
        modal.className = 'modal';
        modal.innerHTML = `
            <div class="modal-content glass-modal">
                <div class="modal-header">
                    <h2><i class="fas fa-play-circle"></i> Watch Demo</h2>
                    <button class="modal-close" onclick="closeDemoModal()">&times;</button>
                </div>
                <div class="modal-body">
                    <div class="demo-video-container">
                        <div class="demo-video-player">
                            <div class="video-wrapper">
                                <video id="demo-video" controls>
                                    <source src="https://www.w3schools.com/html/mov_bbb.mp4" type="video/mp4">
                                    <source src="https://sample-videos.com/video321/mp4/720/big_buck_bunny_720p_1mb.mp4" type="video/mp4">
                                    Your browser does not support the video tag.
                                </video>
                            </div>
                        </div>
                        
                        <div class="video-info">
                            <h3>🎯 How DocuTrust-Premium Works</h3>
                            <p>Watch this quick demo to see how you can transform your document analysis workflow</p>
                        </div>
                        
                        <div class="demo-steps">
                            <div class="demo-step">
                                <span class="step-number">1</span>
                                <span class="step-text">Upload Documents</span>
                            </div>
                            <div class="demo-step">
                                <span class="step-number">2</span>
                                <span class="step-text">AI Processing</span>
                            </div>
                            <div class="demo-step">
                                <span class="step-number">3</span>
                                <span class="step-text">Get Answers</span>
                            </div>
                        </div>
                        
                        <div class="demo-actions">
                            <button class="btn-primary" onclick="closeDemoModal(); window.location.href='workspace.html'">
                                <i class="fas fa-rocket"></i> Start Exploring
                            </button>
                            <button class="btn-secondary" onclick="closeDemoModal()">
                                <i class="fas fa-times"></i> Close
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        `;
        document.body.appendChild(modal);
    }
    
    modal.classList.add('active');
    modal.style.display = 'flex';
    document.body.style.overflow = 'hidden';
    
    const video = document.getElementById('demo-video');
    if (video) {
        video.play().catch(() => {});
    }
}

function closeDemoModal() {
    const modal = document.getElementById('demo-modal');
    if (modal) {
        modal.classList.remove('active');
        modal.style.display = 'none';
        document.body.style.overflow = '';
        
        const video = document.getElementById('demo-video');
        if (video) {
            video.pause();
            video.currentTime = 0;
        }
    }
}

// ============== MAKE FUNCTIONS GLOBALLY ACCESSIBLE ==============
window.showDemoModal = showDemoModal;
window.closeDemoModal = closeDemoModal;
window.showContactSales = showContactSales;
window.toggleMobileMenu = toggleMobileMenu;
window.animateNumber = animateNumber;
window.showFeatureDetails = showFeatureDetails;
window.closeFeatureModal = closeFeatureModal;

// ============== CONSOLE WELCOME ==============
console.log('📊 DocuTrust-Premium - Intelligent Document Analysis');
console.log('🔑 Press "G" to go to workspace');
console.log('🎬 Click "Watch Demo" to see the platform in action');
console.log('📄 Upload documents and get AI-powered answers');