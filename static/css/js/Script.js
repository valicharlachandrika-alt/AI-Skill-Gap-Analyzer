function showMessage() {
    alert("Welcome to AI Skill Gap Analyzer");
}

function validateSkills() {

    let skills =
    document.getElementById("skills").value;

    if(skills.trim() === "")
    {
        alert("Please enter your skills");
        return false;
    }

    return true;
}