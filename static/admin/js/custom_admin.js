// Custom Tour Management Admin JavaScript

document.addEventListener("DOMContentLoaded", () => {
  // Add loading spinner to form submissions
  const forms = document.querySelectorAll("form")
  forms.forEach((form) => {
    form.addEventListener("submit", () => {
      const submitBtn = form.querySelector('input[type="submit"], button[type="submit"]')
      if (submitBtn) {
        submitBtn.innerHTML = '<span class="loading-spinner"></span> Processing...'
        submitBtn.disabled = true
      }
    })
  })

  // Auto-hide success messages after 5 seconds
  const successMessages = document.querySelectorAll(".alert-success")
  successMessages.forEach((message) => {
    setTimeout(() => {
      message.style.transition = "opacity 0.5s ease"
      message.style.opacity = "0"
      setTimeout(() => {
        message.remove()
      }, 500)
    }, 5000)
  })

  // Confirm delete actions
  const deleteLinks = document.querySelectorAll('a[href*="delete"]')
  deleteLinks.forEach((link) => {
    link.addEventListener("click", (e) => {
      if (!confirm("Are you sure you want to delete this item? This action cannot be undone.")) {
        e.preventDefault()
      }
    })
  })

  // Image preview enhancement
  const imageInputs = document.querySelectorAll('input[type="file"][accept*="image"]')
  imageInputs.forEach((input) => {
    input.addEventListener("change", (e) => {
      const file = e.target.files[0]
      if (file) {
        const reader = new FileReader()
        reader.onload = (e) => {
          // Find or create preview element
          let preview = input.parentNode.querySelector(".image-preview-dynamic")
          if (!preview) {
            preview = document.createElement("img")
            preview.className = "image-preview-dynamic"
            preview.style.maxWidth = "200px"
            preview.style.maxHeight = "150px"
            preview.style.marginTop = "10px"
            preview.style.borderRadius = "8px"
            preview.style.boxShadow = "0 2px 4px rgba(0,0,0,0.1)"
            input.parentNode.appendChild(preview)
          }
          preview.src = e.target.result
        }
        reader.readAsDataURL(file)
      }
    })
  })

  // Enhanced table row highlighting
  const tableRows = document.querySelectorAll("table tbody tr")
  tableRows.forEach((row) => {
    row.addEventListener("mouseenter", function () {
      this.style.backgroundColor = "#f7fafc"
      this.style.transform = "scale(1.01)"
      this.style.transition = "all 0.2s ease"
    })

    row.addEventListener("mouseleave", function () {
      this.style.backgroundColor = ""
      this.style.transform = "scale(1)"
    })
  })

  // Auto-refresh for enquiry list (every 5 minutes)
  if (window.location.pathname.includes("contactenquiry")) {
    setInterval(() => {
      // Only refresh if no forms are being edited
      const activeInputs = document.querySelectorAll("input:focus, textarea:focus, select:focus")
      if (activeInputs.length === 0) {
        window.location.reload()
      }
    }, 300000) // 5 minutes
  }

  // Keyboard shortcuts
  document.addEventListener("keydown", (e) => {
    // Ctrl+S to save (prevent default browser save)
    if (e.ctrlKey && e.key === "s") {
      e.preventDefault()
      const saveBtn = document.querySelector('input[name="_save"], button[name="_save"]')
      if (saveBtn) {
        saveBtn.click()
      }
    }

    // Ctrl+N for new item
    if (e.ctrlKey && e.key === "n") {
      e.preventDefault()
      const addBtn = document.querySelector('a[href*="/add/"]')
      if (addBtn) {
        window.location.href = addBtn.href
      }
    }
  })

  // Status color coding for enquiries
  const statusCells = document.querySelectorAll(
    'td:contains("New"), td:contains("In Progress"), td:contains("Responded"), td:contains("Closed")',
  )
  statusCells.forEach((cell) => {
    const text = cell.textContent.trim().toLowerCase()
    if (text.includes("new")) {
      cell.innerHTML = `<span class="status-new">${cell.textContent}</span>`
    } else if (text.includes("in progress")) {
      cell.innerHTML = `<span class="status-in-progress">${cell.textContent}</span>`
    } else if (text.includes("responded")) {
      cell.innerHTML = `<span class="status-responded">${cell.textContent}</span>`
    } else if (text.includes("closed")) {
      cell.innerHTML = `<span class="status-closed">${cell.textContent}</span>`
    }
  })

  // Form validation enhancement
  const requiredFields = document.querySelectorAll("input[required], textarea[required], select[required]")
  requiredFields.forEach((field) => {
    field.addEventListener("blur", function () {
      if (!this.value.trim()) {
        this.style.borderColor = "#f56565"
        this.style.boxShadow = "0 0 0 3px rgba(245, 101, 101, 0.1)"
      } else {
        this.style.borderColor = "#48bb78"
        this.style.boxShadow = "0 0 0 3px rgba(72, 187, 120, 0.1)"
      }
    })
  })

  console.log("Tour Management Admin JavaScript loaded successfully!")
})

// Utility function to show notifications
function showNotification(message, type = "info") {
  const notification = document.createElement("div")
  notification.className = `alert alert-${type}`
  notification.style.position = "fixed"
  notification.style.top = "20px"
  notification.style.right = "20px"
  notification.style.zIndex = "9999"
  notification.style.minWidth = "300px"
  notification.textContent = message

  document.body.appendChild(notification)

  setTimeout(() => {
    notification.remove()
  }, 5000)
}
