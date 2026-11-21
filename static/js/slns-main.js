/**
 * SLNS GRANITE — Main Frontend Interactions
 * High performance, zero bloat, luxury industrial experience
 */

document.addEventListener('DOMContentLoaded', function () {
  'use strict';

  // 1. Auto dismiss alert notifications after 6 seconds
  const alerts = document.querySelectorAll('.alert-dismissible');
  alerts.forEach(function (alert) {
    setTimeout(function () {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      if (bsAlert) {
        bsAlert.close();
      }
    }, 6000);
  });

  // 2. Lightbox Handler
  const lightboxModal = document.getElementById('slnsLightboxModal');
  const lightboxImg = document.getElementById('slnsLightboxImg');
  const lightboxCaption = document.getElementById('slnsLightboxCaption');
  const lightboxClose = document.getElementById('slnsLightboxClose');

  if (lightboxModal && lightboxImg) {
    document.querySelectorAll('[data-lightbox-src]').forEach(function (el) {
      el.addEventListener('click', function (e) {
        e.preventDefault();
        const src = this.getAttribute('data-lightbox-src');
        const caption = this.getAttribute('data-lightbox-caption') || '';
        lightboxImg.src = src;
        if (lightboxCaption) {
          lightboxCaption.textContent = caption;
        }
        lightboxModal.classList.add('active');
        document.body.style.overflow = 'hidden';
      });
    });

    function closeLightbox() {
      lightboxModal.classList.remove('active');
      lightboxImg.src = '';
      document.body.style.overflow = '';
    }

    if (lightboxClose) {
      lightboxClose.addEventListener('click', closeLightbox);
    }

    lightboxModal.addEventListener('click', function (e) {
      if (e.target === lightboxModal || e.target.classList.contains('lightbox-backdrop')) {
        closeLightbox();
      }
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && lightboxModal.classList.contains('active')) {
        closeLightbox();
      }
    });
  }

  // 3. Dynamic Product Enquiry Modal Autofill
  const quoteModalEl = document.getElementById('quoteModal');
  if (quoteModalEl) {
    quoteModalEl.addEventListener('show.bs.modal', function (event) {
      const button = event.relatedTarget;
      if (button) {
        const productName = button.getAttribute('data-product-name');
        if (productName) {
          const productInput = quoteModalEl.querySelector('input[name="product_interested"]');
          if (productInput) {
            productInput.value = productName;
          }
          const modalTitle = quoteModalEl.querySelector('#quoteModalTitle');
          if (modalTitle) {
            modalTitle.textContent = `Request Quotation — ${productName}`;
          }
        }
      }
    });
  }

  // 4. Asynchronous AJAX Enquiry Submission with Dark Industrial Feedback
  const enquiryForms = document.querySelectorAll('.ajax-enquiry-form');
  enquiryForms.forEach(function (form) {
    form.addEventListener('submit', function (e) {
      // If FormData is supported, submit via fetch for seamless UX
      e.preventDefault();

      const submitBtn = form.querySelector('button[type="submit"]');
      const originalBtnHtml = submitBtn ? submitBtn.innerHTML : 'Submit';
      const statusBox = form.querySelector('.form-status-alert');

      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status"></span>Processing...';
      }

      if (statusBox) {
        statusBox.className = 'form-status-alert d-none';
        statusBox.innerHTML = '';
      }

      const formData = new FormData(form);

      fetch(form.action, {
        method: 'POST',
        headers: {
          'X-Requested-With': 'XMLHttpRequest',
        },
        body: formData
      })
      .then(function (response) {
        return response.json().then(function (data) {
          return { status: response.status, ok: response.ok, data: data };
        });
      })
      .then(function (res) {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.innerHTML = originalBtnHtml;
        }

        if (res.ok && res.data.status === 'success') {
          if (statusBox) {
            statusBox.className = 'form-status-alert alert alert-success mt-3';
            statusBox.innerHTML = `<strong>Success!</strong> ${res.data.message}`;
          } else {
            alert(res.data.message);
          }
          form.reset();

          // If inside a modal, optionally close after 2.5s
          const modalParent = form.closest('.modal');
          if (modalParent) {
            setTimeout(function () {
              const modalInstance = bootstrap.Modal.getInstance(modalParent);
              if (modalInstance) {
                modalInstance.hide();
              }
            }, 2500);
          }
        } else {
          const errMsg = res.data.message || 'Error submitting enquiry. Please check the inputs or call directly.';
          if (statusBox) {
            statusBox.className = 'form-status-alert alert alert-danger mt-3';
            statusBox.innerHTML = `<strong>Attention:</strong> ${errMsg}`;
          } else {
            alert(errMsg);
          }
        }
      })
      .catch(function (error) {
        console.error('Submission error:', error);
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.innerHTML = originalBtnHtml;
        }
        if (statusBox) {
          statusBox.className = 'form-status-alert alert alert-danger mt-3';
          statusBox.innerHTML = '<strong>Connection Error:</strong> Could not reach the server. Please call us directly at +91 9959247718.';
        }
      });
    });
  });

  // 5. Active Navbar Link Highlight based on path
  const currentPath = window.location.pathname;
  document.querySelectorAll('.navbar-nav .nav-link').forEach(function (link) {
    const href = link.getAttribute('href');
    if (href === currentPath || (href !== '/' && currentPath.startsWith(href))) {
      link.classList.add('active');
    }
  });

  // 6. Scroll to top button (powderbluesoft.com style)
  const scrollTopBtn = document.getElementById('scrollTopBtn');
  if (scrollTopBtn) {
    scrollTopBtn.addEventListener('click', function (e) {
      e.preventDefault();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

});
