import axios from "axios";


export const $axios = axios.create({
    baseURL: 'http://0.0.0.0:8100/api/',
    headers: {
        'Content-Type': 'application/json',
    }
})