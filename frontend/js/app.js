const BASE = "http://127.0.0.1:8000";

/* AUTH */
async function register() {
    const body = {
        username: reg_username.value,
        password: reg_password.value
    };

    await fetch(`${BASE}/auth/register`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });

    alert("Registered ✅");
}

async function login() {
    const body = {
        username: log_username.value,
        password: log_password.value
    };

    let res = await fetch(`${BASE}/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });

    let data = await res.json();
    alert("Logged in ✅");
    console.log(data);
}

/* CUSTOMERS */
async function createCustomer() {
    const body = {
        full_name: cust_name.value,
        email: cust_email.value,
        phone: cust_phone.value,
        address: cust_address.value
    };

    await fetch(`${BASE}/customers`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });

    alert("Customer Created ✅");
}

async function getCustomer() {
    const id = cust_id_get.value;
    let res = await fetch(`${BASE}/customers/${id}`);
    cust_result.textContent = JSON.stringify(await res.json(), null, 2);
}

async function updateCustomer() {
    const id = cust_id_update.value;

    const body = {
        full_name: cust_update_name.value,
        email: cust_update_email.value,
        phone: cust_update_phone.value,
        address: cust_update_address.value
    };

    await fetch(`${BASE}/customers/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });

    alert("Updated ✅");
}

async function deleteCustomer() {
    const id = cust_id_delete.value;

    await fetch(`${BASE}/customers/${id}`, {
        method: "DELETE"
    });

    alert("Deleted ✅");
}

/* ACCOUNTS */
async function createAccount() {
    const body = {
        customer_id: Number(acc_customer_id.value),
        account_type: acc_type.value,
        initial_deposit: Number(acc_initial.value)
    };

    await fetch(`${BASE}/accounts/create`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });

    alert("Account Created ✅");
}

async function getAccount() {
    const id = acc_id_get.value;

    let res = await fetch(`${BASE}/accounts/${id}`);
    acc_result.textContent = JSON.stringify(await res.json(), null, 2);
}

/* TRANSACTIONS */
async function deposit() {
    const body = {
        account_id: Number(dep_acc_id.value),
        amount: Number(dep_amount.value)
    };

    await fetch(`${BASE}/transactions/deposit`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });

    alert("Deposited ✅");
}

async function withdraw() {
    const body = {
        account_id: Number(with_acc_id.value),
        amount: Number(with_amount.value)
    };

    await fetch(`${BASE}/transactions/withdraw`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });

    alert("Withdrawn ✅");
}

async function transfer() {
    const body = {
        from_account_id: Number(tr_from.value),
        to_account_id: Number(tr_to.value),
        amount: Number(tr_amount.value)
    };

    await fetch(`${BASE}/transactions/transfer`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body)
    });

    alert("Transferred ✅");
}