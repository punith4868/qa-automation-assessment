# Manual Test Cases – OrangeHRM Salary Management

**Application:** OrangeHRM Demo  
**URL:** https://opensource-demo.orangehrmlive.com/web/index.php/auth/login  
**Module:** PIM → Salary Management → Assigned Salary Components

| TC ID | Test Description | Steps | Expected Result | Priority |
|---|---|---|---|---|
| TC_01 | Verify adding a salary component with valid details | 1. Login to OrangeHRM.<br>2. Navigate to PIM and open an employee profile.<br>3. Select Salary.<br>4. Click Add under Assigned Salary Components.<br>5. Enter Salary Component as Basic Salary.<br>6. Select Grade 1, Monthly and United States Dollar.<br>7. Enter 55000 in Amount.<br>8. Click Save. | Salary component should be saved successfully and displayed in the Assigned Salary Components table with the correct details. | High |
| TC_02 | Verify salary amount below the minimum limit | 1. Open the Add Salary Component form.<br>2. Enter Basic Salary.<br>3. Select Grade 1, Monthly and United States Dollar.<br>4. Enter 49999 in Amount.<br>5. Click Save. | Application should display an appropriate validation message and should not save the salary component. | High |
| TC_03 | Verify salary amount above the maximum limit | 1. Open the Add Salary Component form.<br>2. Enter Basic Salary.<br>3. Select Grade 1, Monthly and United States Dollar.<br>4. Enter 60001 in Amount.<br>5. Click Save. | Application should display an appropriate validation message and should not save the salary component. | High |
| TC_04 | Verify minimum salary boundary value | 1. Open the Add Salary Component form.<br>2. Enter Basic Salary.<br>3. Select Grade 1, Monthly and United States Dollar.<br>4. Enter 50000 in Amount.<br>5. Click Save. | Application should accept the minimum salary amount and save the salary component successfully. | High |
| TC_05 | Verify maximum salary boundary value | 1. Open the Add Salary Component form.<br>2. Enter Basic Salary.<br>3. Select Grade 1, Monthly and United States Dollar.<br>4. Enter 60000 in Amount.<br>5. Click Save. | Application should accept the maximum salary amount and save the salary component successfully. | High |
| TC_06 | Verify mandatory field validation | 1. Open an employee profile.<br>2. Navigation to Salary<br>3. Click Add under assigned salary components.<br>4. Leave Salary Component, Currency and Amount empty.<br>5. Click Save. | Application should display validation messages for mandatory fields and should not save the salary component. | High |
| TC_07 | Verify editing an existing salary component | 1. Open an employee profile.<br>2. Navigate to Salary.<br>3. Locate an existing salary component.<br>4. Click Edit.<br>5. Change the amount to another valid value within the selected pay grade range.<br>6. Click Save.<br>7. Verify the updated amount in the Assigned Salary Components table. | The updated salary details should be saved successfully and the new amount should be displayed correctly in the Assigned Salary Components table. | Medium |
| TC_08 | Verify deleting an existing salary component | 1. Open an employee profile.<br>2. Navigate to Salary.<br>3. Locate an existing salary component.<br>4. Click Delete.<br>5. Confirm deletion if prompted.<br>6. Verify the component in the Assigned Salary omponets table. | The salary component should be deleted successfully and should no longer appear in the Assigned Salary Components table. | Medium |





### Test Data

- Employee: punith s
- Salary Component: Basic salary
- Pay Grade: Grade 1
- Pay Frequency: Monthly
- Currency: United States Dollar
- Minimum Salary: 50000
- Maximum Salary: 60000