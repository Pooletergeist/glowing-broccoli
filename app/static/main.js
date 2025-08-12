// Minimal JS for language detection, form submit, and toast notifications

console.log("main.js loaded!");

// const langInput = document.getElementById("lang-input");
// const toastEl = document.getElementById("toast");
// const form = document.getElementById("consent-form");

// function showToast(msg) {
//   toastEl.textContent = msg;
//   toastEl.classList.add("show");
//   setTimeout(() => toastEl.classList.remove("show"), 3000);
// }

// // function debounce(fn, delay) {
// //   let timer;
// //   return (...args) => {
// //     clearTimeout(timer);
// //     timer = setTimeout(() => fn(...args), delay);
// //   };
// // }

// // Language detection on input
// langInput.addEventListener("input", async () => {
//   const text = langInput.value.trim();
//   console.log('hello');
//   if (!text) return;
//   const res = await fetch("/detect-language", {
//     method: "POST",
//     headers: { "Content-Type": "application/json" },
//     body: JSON.stringify({ text }),
//   });
//   const data = await res.json();
//   console.log('started');
//   console.log('data.lang:', data.lang);
//   console.log('langInput.value:', langInput.value);
//   console.log('Are they different?', data.lang !== langInput.value);
//   if (data.lang && data.lang !== langInput.value) {
//     showToast(`Switching to ${data.lang}...`);
//     console.log('detected');
//     console.log('About to reload page...');}
//     // Reload page with new lang param
//     //const url = new URL(window.location);
//     //url.searchParams.set("lang", data.lang);
//     // window.location = url.toString(); // Temporarily disabled for debugging
//   //} else {
//    // console.log('No language change needed');
//   //}
// });

// // Consent form submission
// form.addEventListener("submit", async (e) => {
//   e.preventDefault();
//   const formData = new FormData(form);
//   const data = {
//     first_name: formData.get("first_name"),
//     dob: formData.get("dob"),
//     contact_info: formData.get("contact_info"),
//     consent_given: formData.get("consent_given") === "on",
//   };
//   if (!data.consent_given) {
//     showToast("Please give consent before submitting.");
//     return;
//   }
//   try {
//     const res = await fetch("/submit-consent", {
//       method: "POST",
//       body: new URLSearchParams(data),
//       headers: { "Content-Type": "application/x-www-form-urlencoded" },
//     });
//     const json = await res.json();
//     if (json.status === "success") {
//       showToast("Consent submitted successfully! Now choose reminder type.");
//     } else {
//       showToast("Submission failed.");
//     }
//   } catch {
//     showToast("Error submitting form.");
//   }
// });

// // Reminder bubbles to show toast
// document.getElementById("sms-bubble").addEventListener("click", () => {
//   showToast("SMS app opened — send your message to enroll.");
// });
// document.getElementById("email-bubble").addEventListener("click", () => {
//   showToast("Email app opened — please send to complete signup.");
// });
// document.getElementById("call-bubble").addEventListener("click", () => {
//   showToast("Phone dialer opened — tap call to complete signup.");
// });

