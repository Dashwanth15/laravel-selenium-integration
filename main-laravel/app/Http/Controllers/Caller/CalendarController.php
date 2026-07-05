<?php

namespace App\Http\Controllers\Caller;

use App\Http\Controllers\Controller;

class CalendarController extends Controller
{
    /**
     * Display the calendar page.
     *
     * @return \Illuminate\View\View
     */
    public function index()
    {
        return view('caller.calendar');
    }
}
