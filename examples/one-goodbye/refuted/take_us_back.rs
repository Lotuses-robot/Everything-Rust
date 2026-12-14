use crate::Us;

pub fn take_us_back(us: Us<'static>) -> (Us<'static>, crate::Goodbye) {
    let goodbye_again = us.say_goodbye();
    (us, goodbye_again)
}