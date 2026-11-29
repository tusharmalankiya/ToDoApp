// const host = `http://localhost:5000`;
const host = process.env.REACT_APP_SERVER_URL;
export const registerAPI = `${host}/register`;
export const loginAPI = `${host}/login`;
export const categoriesAPI = `${host}/categories`;
export const tasksAPI = `${host}/tasks`;