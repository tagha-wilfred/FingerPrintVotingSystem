$(document).ready(function () {

    $('#sidebarCollapse').on('click', function () {
      console.log("I have been called")
        $('#sidebar').toggleClass('active');
    });

    const $listItems = $('.mylistitems');

  // Add a click event listener to each list item
  $listItems.click(function() {
    // Remove the 'active' class from all list items
    $listItems.removeClass('active');

    // Add the 'active' class to the clicked list item
    $(this).addClass('active');

    // Perform any other actions you need, like navigating to a new page
    // ...
  });

});

const studentForm = $(document).getElementById('student-form');
const studentTable = $(document).getElementById('student-table');
const students = [];

// Function to create a new student row
function createStudentRow(student) {
  const row = $(document).createElement('tr');
  row.innerHTML = `
    <td>${student.name}</td>
    <td>${student.matricule}</td>
    <td>${student.class}</td>
    <td>
      <button class="btn btn-primary btn-sm edit-btn">Edit</button>
      <button class="btn btn-danger btn-sm delete-btn">Delete</button>
    </td>
  `;
  return row;
}

// Function to display the list of students
function displayStudents() {
  studentTable.querySelector('tbody').innerHTML = '';
  students.forEach((student) => {
    const row = createStudentRow(student);
    studentTable.querySelector('tbody').appendChild(row);
  });
}

// Function to handle form submission
studentForm.addEventListener('submit', (event) => {
  event.preventDefault();
  const formData = new FormData(event.target);
  const student = {
    name: formData.get('name'),
    matricule: formData.get('matricule'),
    class: formData.get('class'),
    picture: formData.get('picture'),
    fingerprint: formData.get('fingerprint'),
    faculty: formData.get('faculty'),
    department: formData.get('department'),
    gender: formData.get('gender'),
  };
  students.push(student);
  displayStudents();
  event.target.reset();
});

// Add event listeners for edit and delete buttons
studentTable.addEventListener('click', (event) => {
  if (event.target.classList.contains('edit-btn')) {
    // Handle edit functionality
  } else if (event.target.classList.contains('delete-btn')) {
    // Handle delete functionality
  }
});

// Initial display of students
displayStudents();


// Get all the list items
const listItems = document.querySelectorAll('.mylistitems');

// Add a click event listener to each list item
listItems.forEach(item => {
  item.addEventListener('click', (e) => {
    // Remove the 'active' class from all list items
    listItems.forEach(i => i.classList.remove('active'));

    // Add the 'active' class to the clicked list item
    e.currentTarget.classList.add('active');

    // Perform any other actions you need, like navigating to a new page
    // ...
  });
});


function FbotonOn() { 
  var textElement = document.getElementById('fingerImage');
  var imageElement = document.createElement('img');
  imageElement.src = "/static/image/placefinger.jpeg";
  imageElement.width = 150;
  imageElement.height = 150;

  // Remplacer le contenu textuel par l'image
  textElement.innerHTML = "";
  textElement.appendChild(imageElement);
  alert("Getting Fingerprint... \n Click ok and place your finger on the fingerprint sensor and remove it");
}